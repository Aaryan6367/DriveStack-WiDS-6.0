# Week 3: Multi-Object Tracking (Kalman Filter + Hungarian Matching)

**What You Will Build This Week:** An object detector has **no memory**—it sees every video frame as a brand-new picture. This week, you will give DriveStack memory by combining a **Kalman Filter** (motion estimator) and the **Hungarian Algorithm** (ID matcher) so every car keeps the exact same ID (`Car #1`, `Car #2`, ...) as it drives across the screen.

**Estimated Time:** 8–10 hours (3.5 hrs watching + 5 hrs coding)

---

## Part 1: Beginner YouTube Playlists (Watch in Order)

1. **Kalman Filters Explained Visually (~1 hr):**
   * [Understanding Kalman Filters Playlist (Parts 1–5) — MATLAB Tech Talks](https://www.youtube.com/playlist?list=PLn8PRpmsu08pzi6EMiYnR-076Mh-q3tWr)
   * [Visually Explained: Kalman Filters (~15 min)](https://www.youtube.com/watch?v=IFeCIbljreY)
2. **Multi-Object Tracking & SORT (~1 hr):**
   * [Self-Driving Cars — Lecture 11.1: Object Tracking Introduction (Andreas Geiger)](https://www.youtube.com/watch?v=OG7f3cG01EE) *(Watch 11.1, 11.2 & 11.3)*
   * [freeCodeCamp: Perception for Self-Driving Cars — Object Tracking Section](https://www.youtube.com/watch?v=cPOtULagNnI) *(Watch `0:35:51–0:52:37`)*
3. **Interactive Python Reading (Free Online Book):**
   * [Kalman and Bayesian Filters in Python — Roger Labbe](https://github.com/rlabbe/Kalman-and-Bayesian-Filters-in-Python) *(Read Chapters 1, 4 & 6)*

---

## Part 2: Plain-English Concept Cheat Sheet

How the classic **SORT** (Simple Online and Realtime Tracking) algorithm works on every single video frame:

1. **Predict (Kalman Filter):** Using each active car's speed from previous frames, predict where its bounding box *should* be in the current frame.
2. **Match (Hungarian Algorithm):** Compare the predicted boxes against the new YOLO detections using an IoU overlap table, and find the best 1-to-1 pairing (`scipy.optimize.linear_sum_assignment`).
3. **Update:** For every matched car, update its Kalman Filter with the new box measurement so its velocity stays accurate.
4. **Birth & Death Rules:**
   * **Unmatched Detection?** Start a tentative new tracker; only display it once it's seen for `min_hits=3` frames (prevents flickering ghost boxes).
   * **Unmatched Tracker?** Maybe the car went behind a pole! Keep predicting its motion for up to `max_age=5` frames before deleting it.

---

## Part 3: Exact Data Needed for Week 3

You need **sequential video frames** (not random isolated snapshots):
* **KITTI Multi-Object Tracking** sequences `0000` (154 frames) and `0001` (447 frames):
  * Official portal: https://www.cvlibs.net/datasets/kitti/eval_tracking.php
  * Put images in `data/raw/kitti_tracking/image_02/0000/`, LiDAR in `velodyne/0000/`, calib in `calib/0000.txt`, and labels in `label_02/0000.txt`.
* **Fallback 3D Detections (Optional Stretch):** [xinshuoweng/AB3DMOT KITTI Guide](https://github.com/xinshuoweng/AB3DMOT/blob/master/docs/KITTI.md)
* **Evaluation Reference:** [yakhyo/sort-tracker](https://github.com/yakhyo/sort-tracker) and [JonathonLuiten/TrackEval](https://github.com/JonathonLuiten/TrackEval)

**Next Step:** Open **`MILESTONE.md`** and launch **`starter_03_tracking.ipynb`**!
