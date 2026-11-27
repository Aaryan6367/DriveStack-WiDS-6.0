"""Week 2 Module: 2D YOLO & 3D LiDAR Object Detectors."""
import numpy as np
from sklearn.cluster import DBSCAN


class Detector2D:
    """Pretrained Ultralytics YOLO detector filtered to road users."""

    def __init__(self, weights: str = "yolov8n.pt", conf: float = 0.35):
        from ultralytics import YOLO
        self.model = YOLO(weights)
        self.conf = conf
        self.road_classes = {0: "Pedestrian", 1: "Cyclist", 2: "Car", 5: "Car", 7: "Car"}

    def predict(self, image_bgr: np.ndarray) -> np.ndarray:
        """Return (N, 5) numpy array of [x1, y1, x2, y2, score]."""
        results = self.model(image_bgr, conf=self.conf, verbose=False)[0]
        dets = []
        for box in results.boxes:
            cls_id = int(box.cls[0])
            if cls_id in self.road_classes:
                x1, y1, x2, y2 = box.xyxy[0].tolist()
                dets.append([x1, y1, x2, y2, float(box.conf[0])])
        return np.array(dets, dtype=np.float32) if dets else np.empty((0, 5), dtype=np.float32)


def detect_3d_dbscan(pts_xyz: np.ndarray, eps: float = 0.6, min_samples: int = 10) -> list:
    """Classical 3D LiDAR clustering baseline returning list of (min_xyz, max_xyz) boxes."""
    roi = (pts_xyz[:, 0] > 0) & (pts_xyz[:, 0] < 50) & (np.abs(pts_xyz[:, 1]) < 20) & (pts_xyz[:, 2] > -1.5)
    pts = pts_xyz[roi]
    if len(pts) < min_samples:
        return []
    labels = DBSCAN(eps=eps, min_samples=min_samples).fit_predict(pts[:, :3])
    boxes = []
    for lbl in set(labels):
        if lbl == -1:
            continue
        cluster = pts[labels == lbl, :3]
        mins, maxs = cluster.min(axis=0), cluster.max(axis=0)
        dims = maxs - mins
        if 0.4 < dims[0] < 8.0 and 0.4 < dims[1] < 4.0 and 0.4 < dims[2] < 4.0:
            boxes.append((mins, maxs))
    return boxes
