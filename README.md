# DriveStack: See, Track & Predict on the Road (WiDS 6.0 — IIT Bombay)

Welcome to **DriveStack**! Over the next **4 weeks**, you will build a miniature self-driving car "brain" that **sees** road objects (Camera + 3D LiDAR), **tracks** them across video frames with persistent IDs, and **predicts** where they will move next—completely on free **Google Colab** or **Kaggle** GPUs.

> **Zero Prior Experience Assumed:** You do **not** need prior Deep Learning, PyTorch, NumPy, Git, or autonomous-driving knowledge to start. Every week begins with beginner YouTube tutorials, plain-English explanations, exact dataset setup commands, and a starter notebook.

---

## Start Here: 5-Minute Setup (Complete Beginners)

You do **not** need to install heavy software on your laptop. Everything runs in your browser using **Google Colab** (a free cloud computer with a GPU).

1. **Watch this 10-min setup video if you have never used Google Colab:**
   * [Google Colab Tutorial for Beginners](https://www.youtube.com/watch?v=RLYoEyIHL6A)
2. **Fork this repository:** Click the **Fork** button at the top-right of this GitHub page so you have your own personal copy to save your work.
3. **Turn on your free GPU in Colab:**
   * Open [colab.research.google.com](https://colab.research.google.com/) → click **GitHub** tab → paste your forked repo URL → open the week's starter notebook.
   * In the top menu, click **Runtime → Change runtime type → T4 GPU → Save**.
4. **Run Cell 1** in every starter notebook—it automatically clones the repo and installs the required Python packages for you.

---

## How This Repository Is Organized

```text
DriveStack-WiDS-6.0/
├── README.md                  # You are here: setup guide, roadmap & glossary
├── requirements.txt           # List of Python libraries installed automatically in Colab
├── .gitignore                 # Prevents Git from accidentally uploading huge datasets
├── run_pipeline.py            # Week 4 "Master Script": connects all 5 files in src/ to make the final video
│
├── data/
│   ├── README.md              # All datasets needed for Weeks 1–4 (links, sizes & download steps)
│   └── download_data.sh       # One-line helper script to download datasets in Colab/Kaggle
│
├── src/                       # Reusable Python toolbox (you fill & connect these in Week 4!)
│   ├── __init__.py            # Tells Python that src/ is an importable folder
│   ├── calibration.py         # Week 1 code: camera–LiDAR coordinate projection
│   ├── detectors.py           # Week 2 code: 2D YOLO + 3D LiDAR object detection
│   ├── tracker.py             # Week 3 code: Kalman Filter + Hungarian matching (Track IDs)
│   ├── predictor.py           # Week 4 code: Constant Velocity & PyTorch LSTM future prediction
│   └── visualizer.py          # Week 4 code: draws boxes, IDs, BEV radar & exports .mp4 video
│
└── weeks/                     # Your week-by-week learning & coding roadmap
    ├── week_01_sense_and_geometry/
    ├── week_02_2d_3d_perception/
    ├── week_03_multi_object_tracking/
    └── week_04_motion_prediction_and_capstone/
```

### How `weeks/`, `src/`, and `run_pipeline.py` Work Together
* **During Weeks 1, 2, and 3**, you work inside the Jupyter notebooks in `weeks/`. Notebooks are great for learning, plotting graphs, and experimenting step by step.
* **During Week 4 (Final Capstone)**, instead of keeping 500 messy lines inside one notebook, you move your clean functions into the 5 files inside `src/`. Then **`run_pipeline.py`** acts as the **Start Button**: it imports all 5 files from `src/` in order (`calibration → detectors → tracker → predictor → visualizer`), feeds a driving video through them frame by frame, and saves your final showcase video (`outputs/drivestack_showcase.mp4`).

---

## 4-Week Curriculum & Weekly Milestones

Click into each week's folder below. Every folder has:
* `README.md` — Beginner YouTube playlists + plain-English concepts + exact data commands for that week.
* `MILESTONE.md` — Your weekly coding assignment and checklist.
* `starter_0X_*.ipynb` — Ready-to-run Colab starter notebook.

| Week | Folder | What You Learn & Build | Dataset Used | Key Metrics |
| :---: | :--- | :--- | :--- | :--- |
| **Week 1** | [Sense & 3D Geometry](weeks/week_01_sense_and_geometry/) | Python/NumPy basics, camera + LiDAR files, 3D-to-2D projection, Bird's-Eye-View plots | KITTI 3D Mini Sample (~150 MB) | Visual sensor alignment |
| **Week 2** | [2D & 3D Perception](weeks/week_02_2d_3d_perception/) | Neural networks, PyTorch basics, 2D YOLO, 3D DBSCAN baseline vs. pretrained PointPillars | Ultralytics KITTI (390 MB) + PointPillars Demo / Kaggle KITTI | **2D mAP@0.5**, **BEV AP@0.5** |
| **Week 3** | [Multi-Object Tracking](weeks/week_03_multi_object_tracking/) | Kalman Filters, Hungarian matching, SORT tracker, keeping stable IDs across frames | KITTI Tracking Seq `0000` | **MOTA**, **HOTA**, **ID Switches** |
| **Week 4** | [Motion Prediction & Capstone](weeks/week_04_motion_prediction_and_capstone/) | Constant Velocity vs. PyTorch LSTM forecaster + wiring `src/` and `run_pipeline.py` | nuScenes `v1.0-mini` (~4 GB) + KITTI Seq `0000` | **ADE**, **FDE** + Final Video |

---

## Plain-English Glossary (No Jargon!)

* **LiDAR (Light Detection and Ranging):** A roof-mounted laser scanner that shoots laser beams and measures exact 3D `(x, y, z)` distances to surrounding cars, buildings, and roads.
* **Point Cloud (`.bin` file):** The list of ~100,000 `(x, y, z, intensity)` 3D points captured by a LiDAR scanner in a single snapshot.
* **Calibration Matrix:** A math table that converts coordinates from the LiDAR's point of view to the Camera's point of view so both sensors line up on the same pixel.
* **BEV (Bird's-Eye View):** A top-down map view looking straight down at the car and surrounding road (like Google Maps / radar).
* **Bounding Box & IoU:** A rectangle (2D) or cube (3D) drawn around a detected object. **IoU (Intersection over Union)** measures how tightly your predicted box overlaps the true box (from 0.0 to 1.0).
* **mAP (mean Average Precision):** The standard 0–100% scorecard for object detectors balancing precision (avoiding false alarms) and recall (not missing real cars).
* **Kalman Filter:** A math algorithm that predicts where a moving object will be in the next frame and smoothly combines that guess with noisy detector boxes.
* **LSTM (Long Short-Term Memory):** A neural network built for sequences (like a car's last 4 positions) to predict its future path.
* **ADE / FDE:** Average and Final distance error (in meters) between your predicted future path and where the car actually drove.

---

## License & Credits
* **Mentor:** Aaryan Agrawal — IIT Bombay (WiDS 6.0)
* **License:** Academic and educational use only. KITTI and nuScenes datasets remain under their respective non-commercial academic licenses.
