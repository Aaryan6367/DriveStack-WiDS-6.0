"""
DriveStack Master Pipeline (Week 4 Capstone Entrypoint)
=======================================================
This script is the 'Start Button' that connects all 4 weeks of your work in `src/`:
  1. src/calibration.py  -> Load KITTI calibration & project 3D LiDAR onto camera
  2. src/detectors.py    -> Run 2D YOLO (camera) + 3D DBSCAN/PointPillars (LiDAR)
  3. src/tracker.py      -> Run Kalman Filter + Hungarian matching for stable Track IDs
  4. src/predictor.py    -> Forecast each tracked vehicle's future path
  5. src/visualizer.py   -> Draw Camera HUD + BEV Radar and save final .mp4 video

Run in Colab or Terminal:
  python run_pipeline.py --sequence 0000 --data-dir data/raw/kitti_tracking --output outputs/drivestack_showcase.mp4
"""
import argparse
import glob
import os
import time
import cv2

# Notice how every single file in src/ is imported and used below!
from src.calibration import load_lidar_bin, parse_calib_file, project_velo_to_image
from src.detectors import Detector2D, detect_3d_dbscan
from src.tracker import SortTracker
from src.predictor import predict_constant_velocity
from src.visualizer import draw_camera_hud, draw_bev_panel, render_split_frame, save_video


def main():
    parser = argparse.ArgumentParser(description="Run DriveStack End-to-End Pipeline")
    parser.add_argument("--sequence", type=str, default="0000", help="KITTI tracking sequence ID (e.g., 0000)")
    parser.add_argument("--data-dir", type=str, default="data/raw/kitti_tracking", help="Root folder of KITTI tracking data")
    parser.add_argument("--weights", type=str, default="yolov8n.pt", help="YOLO weights file (e.g., yolo26n.pt or yolov8n.pt)")
    parser.add_argument("--output", type=str, default="outputs/drivestack_showcase.mp4", help="Output video path")
    parser.add_argument("--max-frames", type=int, default=150, help="Maximum frames to render")
    args = parser.parse_args()

    img_dir = os.path.join(args.data_dir, "image_02", args.sequence)
    velo_dir = os.path.join(args.data_dir, "velodyne", args.sequence)
    calib_path = os.path.join(args.data_dir, "calib", f"{args.sequence}.txt")

    img_paths = sorted(glob.glob(os.path.join(img_dir, "*.png")))[: args.max_frames]
    if not img_paths:
        raise FileNotFoundError(
            f"No PNG frames found in {img_dir}. Check data/README.md to set up KITTI Tracking sequence {args.sequence}."
        )

    # Initialize Week 1-3 modules once before looping over frames
    calib = parse_calib_file(calib_path) if os.path.exists(calib_path) else None
    detector_2d = Detector2D(weights=args.weights, conf=0.35)
    tracker = SortTracker(max_age=5, min_hits=3, iou_threshold=0.3)

    rendered_frames = []
    t_start = time.time()

    for idx, img_path in enumerate(img_paths):
        frame_bgr = cv2.imread(img_path)
        frame_id = os.path.splitext(os.path.basename(img_path))[0]
        bin_path = os.path.join(velo_dir, f"{frame_id}.bin")

        # STEP 1 (Week 1 - src/calibration.py): Load LiDAR & project to camera
        pts_velo = load_lidar_bin(bin_path) if os.path.exists(bin_path) else None
        lidar_uv, lidar_depth = (
            project_velo_to_image(pts_velo, calib, frame_bgr.shape)
            if (pts_velo is not None and calib is not None)
            else (None, None)
        )

        # STEP 2 (Week 2 - src/detectors.py): 2D YOLO + 3D LiDAR detection
        dets_2d = detector_2d.predict(frame_bgr)
        boxes_3d = detect_3d_dbscan(pts_velo) if pts_velo is not None else []

        # STEP 3 (Week 3 - src/tracker.py): Maintain persistent Track IDs + histories
        active_tracks = tracker.update(dets_2d)

        # STEP 4 (Week 4 - src/predictor.py): Predict future paths for each active track
        predictions = {
            trk["id"]: predict_constant_velocity(trk["history"], future_steps=8)
            for trk in active_tracks
        }

        # STEP 5 (Week 4 - src/visualizer.py): Render split-screen Camera HUD + BEV Radar
        cam_hud = draw_camera_hud(frame_bgr, active_tracks, predictions, lidar_uv, lidar_depth)
        bev_panel = draw_bev_panel(pts_velo, boxes_3d, size=frame_bgr.shape[0])
        rendered_frames.append(render_split_frame(cam_hud, bev_panel))

    elapsed = time.time() - t_start
    os.makedirs(os.path.dirname(args.output) or ".", exist_ok=True)
    save_video(rendered_frames, args.output, fps=10)
    print(f"[DriveStack] Saved {len(rendered_frames)} frames to {args.output} ({len(rendered_frames)/max(elapsed,1e-6):.1f} FPS)")


if __name__ == "__main__":
    main()
