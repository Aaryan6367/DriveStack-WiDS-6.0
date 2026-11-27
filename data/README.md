# Complete Dataset Guide (Weeks 1–4)

> **Golden Rule:** Never upload raw datasets (`.png`, `.bin`, `.zip`, `.tgz`) to GitHub! Always keep downloaded data inside `data/raw/` (which `.gitignore` automatically ignores) or attach datasets directly inside Kaggle Notebooks.

---

## Quick Overview: Which Dataset Do You Need Each Week?

| Week | Dataset | Exact Size | Easiest Way to Get It (No Heavy Laptop Downloads) |
| :---: | :--- | :---: | :--- |
| **Week 1** | **KITTI 3D Object Detection** (50–100 frame sample) | ~150 MB (or attach free on Kaggle) | **Option A:** Mentor Google Drive mini-zip (`gdown`) <br> **Option B:** Kaggle KITTI 3D mirror (zero download!) <br> **Option C:** Quick 1-frame test via `bash data/download_data.sh kitti_sample` |
| **Week 2 (2D)** | **Ultralytics KITTI 2D Detection** (`kitti.yaml`) | **390.5 MB** | Auto-downloads in 15 seconds in Colab when you run `YOLO` with `data="kitti.yaml"` (5,985 train / 1,496 val images, 8 classes)! |
| **Week 2 (3D)** | **PointPillars Built-in Demo + KITTI 3D Val Subset** | ~50 MB demo / Kaggle full | Clone `zhulf0804/PointPillars` (comes with real KITTI demo `.bin`/`.txt`/`.png` + pretrained checkpoint), then evaluate on Kaggle KITTI 3D |
| **Week 3** | **KITTI Multi-Object Tracking** (Seq `0000`, `0001`) | ~500 MB per seq | Official KITTI Tracking portal OR Kaggle mirror + AB3DMOT precomputed 3D detections fallback |
| **Week 4** | **nuScenes `v1.0-mini`** (10 urban driving scenes) | ~4.0 GB | One command in Colab/Kaggle: `bash data/download_data.sh nuscenes` |

---

## Step-by-Step Instructions for Every Dataset

### 1. KITTI 3D Object Detection (Weeks 1 & 2)
* **Easiest Method (Kaggle — Zero Download on Your Laptop):**
  1. Create a free account at [kaggle.com](https://www.kaggle.com) → click **Create → New Notebook** → turn on **Accelerator: GPU T4 x2**.
  2. Click **+ Add Input** on the right sidebar and attach:
     * `garymk/kitti-3d-object-detection-dataset` or `klemenko/kitti-dataset`
  3. All `image_2/`, `velodyne/`, `calib/`, and `label_2/` files are instantly available under `/kaggle/input/`!
* **Official KITTI Portal (Full Dataset):**
  * https://www.cvlibs.net/datasets/kitti/eval_object.php?obj_benchmark=3d
  * Files: Left color images (12 GB), Velodyne point clouds (29 GB), Calibration matrices (16 MB), Training labels (5 MB).
* **Understanding Every File Type in KITTI:**
  * `image_2/000000.png` — Standard RGB camera photo (`1242 x 375` pixels).
  * `velodyne/000000.bin` — Binary list of `float32` numbers. Reshaping with `np.fromfile(path, dtype=np.float32).reshape(-1, 4)` gives `N` 3D points with columns `[x, y, z, reflectance]`.
  * `calib/000000.txt` — Text file containing the camera projection matrix `P2`, rectification matrix `R0_rect`, and LiDAR-to-camera matrix `Tr_velo_to_cam`.
  * `label_2/000000.txt` — One object per line: `type truncated occluded alpha x1 y1 x2 y2 h w l x y z ry`.

### 2. Ultralytics KITTI 2D Dataset (Week 2 — 390.5 MB Auto-Download)
* **Docs:** https://docs.ultralytics.com/datasets/detect/kitti
* **Direct Zip Mirror:** `https://github.com/ultralytics/assets/releases/download/v0.0.0/kitti.zip`
* **In Colab:** Running `bash data/download_data.sh kitti_2d` or calling `YOLO("yolo26n.pt").val(data="kitti.yaml")` automatically downloads and unpacks all 7,481 labeled images (5,985 train / 1,496 val).

### 3. KITTI Multi-Object Tracking (Week 3 & Week 4 Final Video)
* **Official Portal:** https://www.cvlibs.net/datasets/kitti/eval_tracking.php
* **What You Need:** Sequences `0000` (154 frames) and `0001` (447 frames) from `data_tracking_image_2.zip`, `data_tracking_velodyne.zip`, `data_tracking_calib.zip`, and `data_tracking_label_2.zip`.
* **Fallback Precomputed 3D Detections:** https://github.com/xinshuoweng/AB3DMOT/blob/master/docs/KITTI.md (so you can still build and evaluate Week 3 tracking even if your Week 2 3D model is slow).

### 4. nuScenes `v1.0-mini` (Week 4 — Trajectory Prediction)
* **Official Tutorial:** https://www.nuscenes.org/tutorials/nuscenes_tutorial.html
* **One-Command Download in Colab/Kaggle:**
  ```bash
  bash data/download_data.sh nuscenes
  ```
* **Important Prediction Dependency:** After downloading, also install the prediction requirements from `nuscenes-devkit`:
  ```bash
  git clone https://github.com/nutonomy/nuscenes-devkit.git
  pip install -q -r nuscenes-devkit/setup/requirements/requirements_prediction.txt
  ```

---

## Expected Folder Layout Inside `data/raw/`

```text
data/raw/
├── kitti_object/          # Weeks 1 & 2
│   ├── image_2/           # 000000.png, ...
│   ├── velodyne/          # 000000.bin, ...
│   ├── calib/             # 000000.txt, ...
│   └── label_2/           # 000000.txt, ...
│
├── kitti_tracking/        # Week 3 & Week 4 Final Video
│   ├── image_02/0000/     # 000000.png, 000001.png, ... (video frames)
│   ├── velodyne/0000/     # 000000.bin, 000001.bin, ... (LiDAR frames)
│   ├── calib/0000.txt     # Calibration matrix for sequence 0000
│   └── label_02/0000.txt  # Ground-truth track IDs per frame
│
└── nuscenes/              # Week 4 Motion Prediction
    ├── maps/
    ├── samples/
    ├── sweeps/
    └── v1.0-mini/
```
