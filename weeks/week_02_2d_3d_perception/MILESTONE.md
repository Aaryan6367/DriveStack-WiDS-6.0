# Week 2 Milestone: 2D YOLO vs. 3D LiDAR Perception Benchmark

**Deadline:** End of Week 2 (Sunday, 11:59 PM)  
**Starter File:** `starter_02_detection.ipynb`  
**What to Submit:** Commit `week2_detection.ipynb` with your metrics table and side-by-side comparison figures.

---

## Step-by-Step Tasks

### Task 1: 2D Object Detection with Pretrained YOLO
1. Load pretrained Ultralytics YOLO (`yolo26n.pt` or `yolov8n.pt`) and run inference on at least **100 KITTI validation images**.
2. Map COCO labels to KITTI classes (`car/truck/bus → Car`, `person → Pedestrian`, `bicycle → Cyclist`).
3. Write your own `compute_iou_2d(box_a, box_b)` function and compute **Precision, Recall, and mAP@0.5** against KITTI ground truth.
4. Measure inference speed in **milliseconds per frame and FPS** on Colab T4 GPU.

### Task 2: Classical 3D LiDAR Detector (RANSAC + DBSCAN)
Build a classical 3D detector without deep learning:
1. Crop points to the front driving region (`0 < x < 50 m`, `-20 < y < 20 m`).
2. Use **Open3D RANSAC** (`pcd.segment_plane(...)`) to remove the ground road plane (compare how much cleaner it is than simple `z > -1.5` thresholding!).
3. Run **DBSCAN** clustering on the remaining points and fit bounding boxes around car-sized clusters.

### Task 3: Deep 3D Detection (PointPillars) & Benchmark Table
1. Run pretrained `zhulf0804/PointPillars` inference on the demo frames + your validation frames.
2. Compute **BEV IoU** and **BEV AP@0.5** (Car class) comparing **DBSCAN Baseline vs. PointPillars**.
3. Create a 3-panel visual comparison on 3 frames:
   * Panel 1: 2D YOLO boxes on RGB image.
   * Panel 2: BEV Ground Truth (green) vs. DBSCAN boxes (red).
   * Panel 3: BEV Ground Truth (green) vs. PointPillars boxes (blue).

---

## Stretch Goals (Optional)
* **Fine-tune YOLO on KITTI:** Train `yolo26n.pt` for 5–10 epochs using `data="kitti.yaml"` and report the mAP improvement over zero-shot weights.
* **Camera–LiDAR Late Fusion:** Project 3D LiDAR boxes onto the 2D camera frame and match them with 2D YOLO classes.

---

## Completion Checklist
- [ ] Verified `compute_iou_2d` and `compute_bev_iou` functions.
- [ ] Benchmark table listing: Model, Modality, mAP@0.5 / BEV AP@0.5, and FPS.
- [ ] Failure analysis: 2 concrete examples showing where 2D camera detection fails vs. where 3D LiDAR fails.
