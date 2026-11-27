# Week 3 Milestone: Multi-Object Tracker & Evaluation

**Deadline:** End of Week 3 (Sunday, 11:59 PM)  
**Starter File:** `starter_03_tracking.ipynb`  
**What to Submit:** Commit `week3_tracking.ipynb` + a short tracking clip/GIF + your hyperparameter ablation table.

---

## Step-by-Step Tasks

### Task 1: Toy Kalman Filter Proof (No Dataset Needed!)
Simulate a car driving at constant velocity over 50 timesteps, add random Gaussian GPS/detector noise ($\sigma = 1.5\text{ m}$), and run a Kalman Filter on the noisy measurements. Plot **True Path vs. Noisy Measurements vs. Kalman Smoothed Path** and print the RMSE improvement.

### Task 2: Complete `SortTracker` on Real Video
Finish the `SortTracker` class in `starter_03_tracking.ipynb` (using `KalmanBoxTracker` + Hungarian matching + `min_hits` + `max_age`):
1. Feed your Week 2 YOLO detections from **KITTI Tracking Sequence `0000`** (154 frames) into `SortTracker`.
2. Draw each tracked object's bounding box, persistent ID (`ID: 3`), unique color, and trailing path (last 15 center points).
3. Export a short video clip (`week3_track_demo.mp4`) and verify IDs remain stable across frames.

### Task 3: Tracking Metrics & Hyperparameter Study
Evaluate your tracker against `label_02/0000.txt` (using `TrackEval` or `motmetrics`):
1. Report **MOTA**, **IDF1 / HOTA**, **False Positives**, and **ID Switches (IDSW)**.
2. Test **3 combinations** of `(max_age, iou_threshold)` (e.g., `max_age = 1, 5, 15`) in a small Markdown table and explain the trade-off between ID Switches and False Positives.

---

## Stretch Goal (Optional)
* Upgrade tracking from 2D pixel boxes to **3D LiDAR boxes** (AB3DMOT style using BEV IoU) and compare ID Switches during occlusions.

---

## Completion Checklist
- [ ] Synthetic Kalman filter plot showing clear RMSE drop.
- [ ] Working `SortTracker` running on all 154 frames of KITTI Sequence `0000`.
- [ ] Hyperparameter ablation table with MOTA & ID Switches.
- [ ] Rendered tracking demo clip/GIF.
