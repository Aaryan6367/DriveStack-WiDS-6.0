# Week 1: Sense & 3D Geometry (Zero-to-One Guide)

**What You Will Build This Week:** You will learn how to load real self-driving camera images and 3D laser scans (LiDAR), explore what objects exist in the dataset, project 3D laser points onto a 2D photograph, and draw a top-down Bird's-Eye-View (BEV) map of the road.

**Estimated Time:** 8–10 hours (4 hrs watching + 5 hrs coding)

---

## Part 1: Beginner YouTube Playlists (Watch in Order)

### Step 0 — Tooling Refresh (Skip ONLY if you already know Colab & NumPy)
* [Google Colab Tutorial for Beginners (~15 min)](https://www.youtube.com/watch?v=RLYoEyIHL6A) — How to run Python in your browser with a free GPU.
* [Python NumPy Tutorial for Beginners — freeCodeCamp (~1 hr)](https://www.youtube.com/watch?v=QUT1VHiLmmI) — Arrays, slicing, shapes, and matrix math (essential for LiDAR point clouds!).

### Step 1 — Mandatory Week 1 Watchlist (~3 hours)
1. **How Self-Driving Cars Work (~15 min):**
   * [Self-Driving Cars — Lecture 1.1: Introduction (Prof. Andreas Geiger)](https://www.youtube.com/watch?v=_q4WUxgwDeg)
2. **Matrix & 3D Transformation Intuition (~1.5 hrs — Watch Videos 1–4 & 7):**
   * [Essence of Linear Algebra Playlist — 3Blue1Brown](https://www.youtube.com/playlist?list=PLZHQObOWTQDPD3MizzM2xVFitgF8hE_ab)
3. **How Cameras Turn 3D World Points into 2D Pixels (~45 min):**
   * [Camera Calibration: Overview — Prof. Shree Nayar (Columbia)](https://www.youtube.com/watch?v=S-UHiFsn-GI)
   * [Camera Calibration & Projection Matrices — Prof. Shree Nayar](https://www.youtube.com/watch?v=GUbWsXU1mac)
4. **KITTI Coordinate Systems & Visualization (~15 min):**
   * [KITTI 3D Data Visualization | Homogeneous Transformations](https://www.youtube.com/watch?v=tb1H42kE0eE)

---

## Part 2: Plain-English Concept Cheat Sheet

A self-driving car has **two different coordinate systems**:
1. **LiDAR (Velodyne) Coordinates:** `X` = straight ahead, `Y` = left, `Z` = up.
2. **Camera Coordinates:** `X` = right, `Y` = down, `Z` = straight ahead (depth).

Because the LiDAR sits on the roof and the camera sits behind the windshield, we multiply every 3D LiDAR point $\mathbf{x}_{\text{velo}} = [x, y, z, 1]^T$ by three calibration matrices provided in `calib/*.txt`:

$$\mathbf{y}_{\text{img}} = P_2 \cdot R_{0\_\text{rect}} \cdot Tr_{\text{velo\_to\_cam}} \cdot \mathbf{x}_{\text{velo}}$$

* $Tr_{\text{velo\_to\_cam}}$ moves the point from the roof LiDAR to the camera's location.
* $R_{0\_\text{rect}}$ straightens tiny lens/alignment tilts.
* $P_2$ projects the 3D point onto the 2D camera photo, giving $[u', v', w]^T$. Dividing by depth $w$ gives exact pixel coordinates $(u = u'/w,\ v = v'/w)$.

**Two bugs every beginner hits (and how to avoid them):**
1. **Always remove points behind the car (`z_cam <= 0`) BEFORE dividing by `w`** — otherwise cars behind you get flipped upside down onto the front image!
2. **Always clip pixels to image size** (`0 <= u < width` and `0 <= v < height`).

---

## Part 3: Exact Data Needed for Week 1

You need **50–100 frames** of KITTI 3D Object Detection (`image_2`, `velodyne`, `calib`, `label_2`).
* **Fastest option (Zero download on laptop):** Open a free **Kaggle Notebook**, attach `garymk/kitti-3d-object-detection-dataset`, and point your notebook to `/kaggle/input/`.
* **Colab option:** Download the mentor's 150 MB mini-pack (link shared on WhatsApp/Discord) OR run `bash data/download_data.sh kitti_sample` for a 1-frame sanity test.
* See [`../../data/README.md`](../../data/README.md) for full details on every file format.

---

## Reference Repositories
* [azureology/kitti-velo2cam](https://github.com/azureology/kitti-velo2cam)
* [MohamedHussein736/Camera-Lidar-Projection](https://github.com/MohamedHussein736/Camera-Lidar-Projection)

**Next Step:** Open **`MILESTONE.md`** in this folder and then launch **`starter_01_calibration.ipynb`** in Google Colab!
