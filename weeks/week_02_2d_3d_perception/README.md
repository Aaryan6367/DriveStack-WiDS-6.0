# Week 2: 2D Camera (YOLO) & 3D LiDAR Object Detection

**What You Will Build This Week:** You will learn how neural networks detect objects, run a state-of-the-art pretrained 2D detector (**YOLO**) on KITTI road images, build a classical 3D LiDAR detector from scratch (**RANSAC + DBSCAN**), and compare it against a deep 3D detector (**PointPillars**).

**Estimated Time:** 8–10 hours (4 hrs watching + 5 hrs coding)

---

## Part 1: Beginner YouTube Playlists (Watch in Order)

### Step 1 — Neural Networks & PyTorch from Scratch (~1.5 hrs)
1. [Neural Networks Playlist (Chapters 1–4) — 3Blue1Brown](https://www.youtube.com/playlist?list=PLZHQObOWTQDNU6R1_67000Dx_ZCJB-3pi) *(Best visual explanation of weights, gradients, and backprop)*
2. [PyTorch for Deep Learning Full Course — Daniel Bourke / freeCodeCamp](https://www.youtube.com/watch?v=V_xro1bcAuA)
   * *Watch ONLY:* **Chapter 0 (PyTorch Tensors)** `0:40:00–2:15:00` and **Chapter 3 (CNN Intuition)** `17:13:32–18:29:00`.

### Step 2 — 2D & 3D Object Detection (~1.5 hrs)
3. [Self-Driving Cars — Lecture 10.1: Object Detection Intro (Andreas Geiger)](https://www.youtube.com/watch?v=uxLmWOQ1Zpg)
4. [freeCodeCamp: Perception for Self-Driving Cars](https://www.youtube.com/watch?v=cPOtULagNnI)
   * *Watch:* **2D YOLO Detection** (`0:20:45–0:35:51`) and **3D LiDAR Detection** (`1:20:58–1:40:24`).
5. [Self-Driving Cars — Lecture 10.5: 3D Object Detection (Andreas Geiger)](https://www.youtube.com/watch?v=JEVtVrNFb30)

---

## Part 2: Plain-English Concept Cheat Sheet

* **Why do we need BOTH 2D Camera and 3D LiDAR detection?**
  * **Camera (YOLO):** Amazing at recognizing *what* an object is (car vs. pedestrian vs. cyclist) using color and texture, but cannot measure exact distance in meters.
  * **LiDAR (DBSCAN / PointPillars):** Measures exact 3D position and size in meters even at night, but cannot read traffic signs or see colors.
* **What is RANSAC + DBSCAN (Classical 3D Baseline)?**
  * Step 1 (**RANSAC**): Finds the flat ground/road plane and deletes all road points so only cars/poles/buildings remain.
  * Step 2 (**DBSCAN**): Groups nearby remaining 3D points into clusters—each car-sized cluster becomes a 3D bounding box!
* **What is PointPillars (Deep 3D Detector)?**
  * Instead of guessing clusters by hand, PointPillars turns the 3D point cloud into vertical columns ("pillars"), flattens them into a 2D Bird's-Eye-View pseudo-image, and runs a fast 2D CNN to predict oriented 3D boxes.

---

## Part 3: Exact Data & Pretrained Models for Week 2

1. **2D Detection Data (390.5 MB — Auto-downloads in 15 seconds in Colab!):**
   * Run `bash data/download_data.sh kitti_2d` OR simply run Ultralytics with `data="kitti.yaml"` (5,985 train / 1,496 val images across 8 road classes).
   * Reference Colab: [Official Ultralytics KITTI Notebook](https://colab.research.google.com/github/ultralytics/notebooks/blob/main/notebooks/how-to-train-ultralytics-yolo-on-kitti-detection-dataset.ipynb)
2. **3D Detection Data + Pretrained PointPillars (Zero `spconv` headaches!):**
   * Clone `zhulf0804/PointPillars` directly in Colab:
     ```bash
     git clone https://github.com/zhulf0804/PointPillars.git
     ```
   * It includes built-in real KITTI demo files (`pointpillars/dataset/demo_data/test/000002.bin`, `.txt`, `.png`) and a pretrained checkpoint (`pretrained/epoch_160.pth`)! For larger validation (100+ frames), use your Week 1 KITTI dataset / Kaggle mirror.

**Next Step:** Open **`MILESTONE.md`** and then launch **`starter_02_detection.ipynb`**!
