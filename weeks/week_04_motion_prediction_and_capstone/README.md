# Week 4: Motion Forecasting & End-to-End DriveStack Capstone

**What You Will Build This Week:**
1. **Part A (Motion Prediction):** Train a lightweight PyTorch **LSTM** on real driving trajectories (**nuScenes `v1.0-mini`**) to predict where vehicles will move over the next 4–6 seconds, and prove it beats a Constant Velocity physics baseline.
2. **Part B (Final Capstone Integration):** Connect all 4 weeks of work inside `src/` and run `run_pipeline.py` to generate your final portfolio video (`outputs/drivestack_showcase.mp4`)!

**Estimated Time:** 10–12 hours (3 hrs watching + 8 hrs training, wiring `src/`, and polishing)

---

## Part 1: Beginner YouTube Playlists (Watch in Order)

1. **Sequence Neural Networks — LSTMs & Transformers (~1 hr):**
   * [Long Short-Term Memory (LSTM), Clearly Explained — StatQuest (~20 min)](https://www.youtube.com/watch?v=YCzL96nL7j0)
   * [Attention in Transformers, Step-by-Step — 3Blue1Brown (~26 min)](https://www.youtube.com/watch?v=eMlx5fFNoYc)
2. **How Autonomous Driving Companies Predict Motion (~1 hr):**
   * [Motion Forecasting — Waabi CVPR 2023 Self-Driving Tutorial](https://www.youtube.com/watch?v=8Mr7k8fJGqE)
3. **Interactive Colab Walkthrough (Run This First!):**
   * [Official nuScenes Prediction Tutorial (Google Colab)](https://colab.research.google.com/github/nutonomy/nuscenes-devkit/blob/master/python-sdk/tutorials/prediction_tutorial.ipynb)

---

## Part 2: Plain-English Guide to `src/` and `run_pipeline.py`

In Weeks 1–3, you coded inside `.ipynb` notebooks. In real engineering jobs, teams organize code into clean `.py` modules inside a `src/` ("source code") folder and run everything from a single entrypoint script called `run_pipeline.py`.

Here is **exactly** how `run_pipeline.py` uses every single file in `src/` on every video frame:

```text
  KITTI Frame (RGB Photo + LiDAR .bin + Calib .txt)
         │
         ├──► 1. src/calibration.py  ──► Loads calibration matrices & projects 3D LiDAR onto the photo
         │
         ├──► 2. src/detectors.py    ──► Runs 2D YOLO (camera boxes) + 3D DBSCAN/PointPillars (LiDAR boxes)
         │
         ├──► 3. src/tracker.py      ──► Matches boxes across frames -> assigns stable IDs + records past path
         │
         ├──► 4. src/predictor.py    ──► Reads each track's past path -> predicts future trajectory (CV / LSTM)
         │
         └──► 5. src/visualizer.py   ──► Draws boxes, IDs, trails, predicted paths & BEV radar -> saves .mp4!
```

You can run the complete pipeline directly from a Google Colab cell or terminal using one command:
```bash
python run_pipeline.py --sequence 0000 --data-dir data/raw/kitti_tracking --output outputs/drivestack_showcase.mp4
```

---

## Part 3: Exact Data Needed for Week 4

1. **Part A (Trajectory Prediction Training):** Download **nuScenes `v1.0-mini`** (~4 GB) in one line:
   ```bash
   bash data/download_data.sh nuscenes
   ```
2. **Part B (Final Showcase Video):** Reuse your **KITTI Tracking Sequence `0000`** from Week 3.

**Next Step:** Open **`MILESTONE.md`** — your Final Capstone Project Assignment!
