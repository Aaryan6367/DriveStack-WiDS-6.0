"""Week 3 Module: Kalman Filter + Hungarian Multi-Object Tracker (SORT)."""
import numpy as np
from scipy.optimize import linear_sum_assignment
from filterpy.kalman import KalmanFilter


def compute_iou_matrix(dets: np.ndarray, trks: np.ndarray) -> np.ndarray:
    if len(dets) == 0 or len(trks) == 0:
        return np.zeros((len(dets), len(trks)), dtype=np.float32)
    xx1 = np.maximum(dets[:, 0:1], trks[:, 0:1].T)
    yy1 = np.maximum(dets[:, 1:2], trks[:, 1:2].T)
    xx2 = np.minimum(dets[:, 2:3], trks[:, 2:3].T)
    yy2 = np.minimum(dets[:, 3:4], trks[:, 3:4].T)
    inter = np.maximum(0.0, xx2 - xx1) * np.maximum(0.0, yy2 - yy1)
    area_d = (dets[:, 2] - dets[:, 0]) * (dets[:, 3] - dets[:, 1])
    area_t = (trks[:, 2] - trks[:, 0]) * (trks[:, 3] - trks[:, 1])
    return inter / (area_d[:, None] + area_t[None, :] - inter + 1e-6)


class KalmanBoxTracker:
    """Tracks a single 2D bounding box [x1, y1, x2, y2] with constant velocity."""
    count = 1

    def __init__(self, bbox):
        self.kf = KalmanFilter(dim_x=7, dim_z=4)
        self.kf.F = np.array([
            [1, 0, 0, 0, 1, 0, 0],
            [0, 1, 0, 0, 0, 1, 0],
            [0, 0, 1, 0, 0, 0, 1],
            [0, 0, 0, 1, 0, 0, 0],
            [0, 0, 0, 0, 1, 0, 0],
            [0, 0, 0, 0, 0, 1, 0],
            [0, 0, 0, 0, 0, 0, 1],
        ], dtype=float)
        self.kf.H = np.eye(4, 7, dtype=float)
        self.kf.P[4:, 4:] *= 1000.0
        self.kf.P *= 10.0
        self.kf.x[:4] = self._bbox_to_z(bbox)

        self.id = KalmanBoxTracker.count
        KalmanBoxTracker.count += 1
        self.time_since_update = 0
        self.hits = 1
        cx, cy = 0.5 * (bbox[0] + bbox[2]), 0.5 * (bbox[1] + bbox[3])
        self.history = [(cx, cy)]

    @staticmethod
    def _bbox_to_z(bbox):
        w = max(1.0, bbox[2] - bbox[0])
        h = max(1.0, bbox[3] - bbox[1])
        return np.array([bbox[0] + w / 2.0, bbox[1] + h / 2.0, w * h, w / h]).reshape((4, 1))

    @staticmethod
    def _x_to_bbox(x):
        w = np.sqrt(max(1.0, x[2] * x[3]))
        h = max(1.0, x[2] / w)
        return np.array([x[0] - w / 2.0, x[1] - h / 2.0, x[0] + w / 2.0, x[1] + h / 2.0]).flatten()

    def predict(self):
        if self.kf.x[6] + self.kf.x[2] <= 0:
            self.kf.x[6] = 0.0
        self.kf.predict()
        self.time_since_update += 1
        return self._x_to_bbox(self.kf.x)

    def update(self, bbox):
        self.time_since_update = 0
        self.hits += 1
        self.kf.update(self._bbox_to_z(bbox))
        cx, cy = 0.5 * (bbox[0] + bbox[2]), 0.5 * (bbox[1] + bbox[3])
        self.history.append((cx, cy))
        if len(self.history) > 20:
            self.history.pop(0)


class SortTracker:
    """Manages all active Kalman trackers using Hungarian IoU matching."""

    def __init__(self, max_age: int = 5, min_hits: int = 3, iou_threshold: float = 0.3):
        self.max_age = max_age
        self.min_hits = min_hits
        self.iou_threshold = iou_threshold
        self.trackers = []

    def update(self, detections: np.ndarray) -> list:
        """Update tracks with (N, 5) detections and return list of active track dicts."""
        preds = np.array([t.predict() for t in self.trackers]) if self.trackers else np.empty((0, 4))

        matched, unmatched_dets = [], list(range(len(detections)))
        if len(detections) > 0 and len(preds) > 0:
            iou_mat = compute_iou_matrix(detections[:, :4], preds)
            row_ind, col_ind = linear_sum_assignment(1.0 - iou_mat)
            unmatched_dets = [d for d in range(len(detections)) if d not in row_ind]
            for r, c in zip(row_ind, col_ind):
                if iou_mat[r, c] < self.iou_threshold:
                    unmatched_dets.append(r)
                else:
                    matched.append((r, c))

        for det_idx, trk_idx in matched:
            self.trackers[trk_idx].update(detections[det_idx, :4])

        for det_idx in unmatched_dets:
            self.trackers.append(KalmanBoxTracker(detections[det_idx, :4]))

        # Remove dead trackers and return confirmed active tracks
        self.trackers = [t for t in self.trackers if t.time_since_update <= self.max_age]
        active = []
        for t in self.trackers:
            if t.hits >= self.min_hits and t.time_since_update == 0:
                active.append({
                    "id": t.id,
                    "bbox": t._x_to_bbox(t.kf.x),
                    "history": np.array(t.history, dtype=np.float32),
                })
        return active
