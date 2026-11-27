"""Week 1 Module: KITTI Camera–LiDAR Calibration and Coordinate Projections."""
import numpy as np


def load_lidar_bin(bin_path: str) -> np.ndarray:
    """Load KITTI Velodyne .bin file as (N, 4) float32 array [x, y, z, reflectance]."""
    return np.fromfile(bin_path, dtype=np.float32).reshape(-1, 4)


def parse_calib_file(filepath: str) -> dict:
    """Parse KITTI calibration file (handles both object and tracking formats)."""
    data = {}
    with open(filepath, "r") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            if ":" in line:
                key, val = line.split(":", 1)
            else:
                parts = line.split()
                key, val = parts[0], " ".join(parts[1:])
            data[key.strip()] = np.array([float(x) for x in val.split()])

    calib = {"P2": data["P2"].reshape(3, 4)}

    r0_key = "R0_rect" if "R0_rect" in data else "R_rect"
    r0 = np.eye(4)
    r0[:3, :3] = data[r0_key].reshape(3, 3)
    calib["R0_rect"] = r0

    tr_key = "Tr_velo_to_cam" if "Tr_velo_to_cam" in data else "Tr_velo_cam"
    tr = np.eye(4)
    tr[:3, :4] = data[tr_key].reshape(3, 4)
    calib["Tr_velo_to_cam"] = tr
    return calib


def project_velo_to_image(pts_3d_velo: np.ndarray, calib: dict, img_shape: tuple):
    """Project Nx4 LiDAR points onto 2D camera pixels (u, v) and return depth."""
    pts_homo = np.hstack([pts_3d_velo[:, :3], np.ones((pts_3d_velo.shape[0], 1))])
    pts_cam = calib["R0_rect"] @ calib["Tr_velo_to_cam"] @ pts_homo.T
    depth = pts_cam[2, :]
    valid = depth > 0.1
    pts_cam, depth = pts_cam[:, valid], depth[valid]

    pts_img = calib["P2"] @ pts_cam
    u = pts_img[0, :] / pts_img[2, :]
    v = pts_img[1, :] / pts_img[2, :]

    h, w = img_shape[:2]
    mask = (u >= 0) & (u < w) & (v >= 0) & (v < h)
    return np.vstack([u[mask], v[mask]]).T, depth[mask]
