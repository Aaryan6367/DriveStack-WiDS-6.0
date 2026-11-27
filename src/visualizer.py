"""Week 4 Module: Synchronized Camera HUD + Bird's-Eye-View (BEV) Video Renderer."""
import cv2
import numpy as np


def _id_to_color(track_id: int) -> tuple:
    rng = np.random.default_rng(track_id * 97)
    return tuple(int(c) for c in rng.integers(80, 255, size=3))


def draw_camera_hud(image_bgr: np.ndarray, tracks: list, predictions: dict, lidar_uv=None, lidar_depth=None) -> np.ndarray:
    """Draw optional LiDAR dots, tracked boxes, IDs, trails, and predicted future paths."""
    canvas = image_bgr.copy()

    if lidar_uv is not None and lidar_depth is not None and len(lidar_uv) > 0:
        norm_d = np.clip(lidar_depth / 50.0, 0, 1)
        for (u, v), d in zip(lidar_uv[::3], norm_d[::3]):
            color = (int(255 * d), int(255 * (1 - abs(d - 0.5) * 2)), int(255 * (1 - d)))
            cv2.circle(canvas, (int(u), int(v)), 1, color, -1)

    for trk in tracks:
        tid = trk["id"]
        x1, y1, x2, y2 = [int(v) for v in trk["bbox"]]
        color = _id_to_color(tid)
        cv2.rectangle(canvas, (x1, y1), (x2, y2), color, 2)
        cv2.putText(canvas, f"ID {tid}", (x1, max(18, y1 - 6)), cv2.FONT_HERSHEY_SIMPLEX, 0.55, color, 2)

        # Past trajectory trail (solid line)
        hist = trk["history"]
        for i in range(1, len(hist)):
            p1 = (int(hist[i - 1][0]), int(hist[i - 1][1]))
            p2 = (int(hist[i][0]), int(hist[i][1]))
            cv2.line(canvas, p1, p2, color, 2)

        # Predicted future path (dotted/bright circles)
        if tid in predictions:
            for pt in predictions[tid]:
                cv2.circle(canvas, (int(pt[0]), int(pt[1])), 3, (0, 255, 255), -1)

    return canvas


def draw_bev_panel(pts_xyz: np.ndarray, boxes_3d: list, size: int = 375, max_range: float = 50.0) -> np.ndarray:
    """Render a top-down Bird's-Eye-View LiDAR radar panel."""
    bev = np.zeros((size, size, 3), dtype=np.uint8)
    scale = size / (2.0 * max_range)

    def to_px(x, y):
        col = int(size / 2 - y * scale)
        row = int(size - x * scale)
        return col, row

    if pts_xyz is not None and len(pts_xyz) > 0:
        valid = (pts_xyz[:, 0] > 0) & (pts_xyz[:, 0] < max_range) & (np.abs(pts_xyz[:, 1]) < max_range)
        for x, y in pts_xyz[valid, :2][::2]:
            c, r = to_px(x, y)
            if 0 <= c < size and 0 <= r < size:
                bev[r, c] = (140, 140, 140)

    for mins, maxs in boxes_3d:
        p1 = to_px(maxs[0], maxs[1])
        p2 = to_px(mins[0], mins[1])
        cv2.rectangle(bev, p1, p2, (0, 220, 255), 2)

    # Ego-vehicle marker at bottom center
    cv2.circle(bev, (size // 2, size - 8), 5, (0, 255, 0), -1)
    cv2.putText(bev, "BEV LiDAR Radar", (10, 22), cv2.FONT_HERSHEY_SIMPLEX, 0.55, (255, 255, 255), 1)
    return bev


def render_split_frame(camera_bgr: np.ndarray, bev_bgr: np.ndarray) -> np.ndarray:
    """Stitch Camera HUD (left) and BEV Radar (right) side-by-side."""
    h = camera_bgr.shape[0]
    bev_resized = cv2.resize(bev_bgr, (h, h))
    return np.hstack([camera_bgr, bev_resized])


def save_video(frames: list, output_path: str, fps: int = 10):
    if not frames:
        raise ValueError("No frames provided to save_video().")
    h, w = frames[0].shape[:2]
    writer = cv2.VideoWriter(output_path, cv2.VideoWriter_fourcc(*"mp4v"), fps, (w, h))
    for frame in frames:
        writer.write(frame)
    writer.release()
