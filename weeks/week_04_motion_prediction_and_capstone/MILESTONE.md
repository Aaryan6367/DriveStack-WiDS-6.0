# Week 4 Final Capstone Assignment: Build & Ship DriveStack

**Deadline:** Final Day of Week 4 (WiDS 6.0 Final Evaluation)  
**Starter File:** `starter_04_prediction.ipynb` + `src/*.py` + `run_pipeline.py`  
**Final Submission:** Your forked GitHub repository containing:
1. Completed `week4_prediction.ipynb` (Part A)
2. Updated modular Python files inside `src/` + working `run_pipeline.py` (Part B)
3. Final stitched demo video `drivestack_showcase.mp4` + updated root `README.md` with your 4-week metrics table (Part C)

---

## Part A: Motion Forecasting on nuScenes `v1.0-mini` (40%)

1. **Extract Agent-Centric Trajectories:**
   * Use `nuscenes.prediction.PredictHelper` to extract vehicle tracks with **2 seconds of past history** (4 steps at 2 Hz) and **4–6 seconds of future** (8–12 steps) in agent-local coordinates.
   * **Leak-Free Split:** Put 8 scenes in Train and 2 completely separate scenes in Validation.
2. **Physics Baseline (Constant Velocity):**
   * Extrapolate linearly from the last two past steps and compute Validation **ADE** and **FDE** (in meters).
3. **Train a PyTorch LSTM Forecaster:**
   * Train `MotionPredictionLSTM` (using Smooth L1 or MSE loss + AdamW optimizer) on the 8 training scenes.
   * Plot Train vs. Validation loss curves, save your trained weights (`lstm_predictor.pth`), and compare LSTM **ADE / FDE** against Constant Velocity.
4. **Qualitative Plots:**
   * Plot 5 validation trajectories showing Past (blue), Ground Truth Future (green), Constant Velocity (gray dashed), and LSTM Prediction (orange).

---

## Part B: Connect Your Pipeline in `src/` & `run_pipeline.py` (35%)

Every file inside `src/` already has working starter code—upgrade them with your best Week 1–4 improvements:

1. **`src/calibration.py`** — Verify `parse_calib_file()` and `project_velo_to_image()` match your Week 1 code.
2. **`src/detectors.py`** — Plug in your chosen YOLO weights (`yolo26n.pt` / `yolov8n.pt` or fine-tuned weights) and RANSAC+DBSCAN / PointPillars 3D detector.
3. **`src/tracker.py`** — Plug in your tuned `(max_age, iou_threshold)` from your Week 3 ablation study.
4. **`src/predictor.py`** — Load your trained `lstm_predictor.pth` (or use `predict_constant_velocity` as fallback).
5. **`src/visualizer.py`** — Customize the HUD colors, Track ID labels, trajectory trails, and Bird's-Eye-View radar panel.
6. **Run the full pipeline end-to-end:**
   ```bash
   python run_pipeline.py --sequence 0000 --data-dir data/raw/kitti_tracking --output outputs/drivestack_showcase.mp4
   ```

---

## Part C: Final Video & Portfolio README (25%)

1. **Showcase Video (`drivestack_showcase.mp4`, 15–30 seconds):**
   * Left Panel: Camera feed with bounding boxes, persistent Track IDs, depth-colored LiDAR points (optional), and motion trails.
   * Right Panel: Bird's-Eye-View radar showing LiDAR points, detected 3D clusters/boxes, past paths, and **predicted future trajectories**.
2. **Master Results Table in your Repo `README.md`:**
   * Add a table reporting your real numbers from all 4 weeks: **2D mAP@0.5**, **3D BEV AP@0.5 (DBSCAN vs. PointPillars)**, **MOTA & ID Switches**, **ADE & FDE (ConstVel vs. LSTM)**, and **Pipeline FPS**.
   * Include a short 5-line **"Limitations & Next Steps"** section.

---

## Stretch Goals (Optional Distinction)
* Train a **Multimodal Transformer** predicting $K=5$ future paths and report **$\text{minADE}_5 / \text{minFDE}_5$**.
* Add **Ego-Motion Compensation** so tracks stay stationary in world coordinates when our own car turns.

---

## Grading Rubric (100 Points)

| Category | Points | Full-Credit Criteria |
| :--- | :---: | :--- |
| **Part A: Motion Prediction** | 30 | Leak-free scene split, working ConstVel + LSTM models, verified ADE/FDE improvement |
| **Part B: Modular `src/` + `run_pipeline.py`** | 25 | Clean imports, runs cleanly via CLI/Colab without manual hacks |
| **Part C: Final Showcase Video** | 25 | Synchronized Camera + BEV HUD showing boxes, stable IDs, and predicted paths |
| **Documentation & Report** | 10 | Clear README, complete 4-week metrics table, insightful limitations |
| **Weekly Consistency / Stretch** | 10 | Timely Week 1–3 milestones or completed stretch goal |
