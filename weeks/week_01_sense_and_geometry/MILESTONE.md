# Week 1 Milestone: Multi-Sensor EDA & Camera–LiDAR Projection

**Deadline:** End of Week 1 (Sunday, 11:59 PM)  
**Starter File:** `starter_01_calibration.ipynb`  
**What to Submit:** Commit your completed notebook (`week1_solution.ipynb`) to your forked GitHub repo with all plots visible.

---

## Step-by-Step Tasks

### Task 1: Explore the Dataset (EDA across 50+ frames)
Write Python code using `pandas` and `matplotlib` to inspect `label_2/*.txt` and `velodyne/*.bin` across at least **50 KITTI frames**:
1. Plot a bar chart counting how many `Car`, `Pedestrian`, `Cyclist`, `Van`, and `Truck` objects appear.
2. Plot a histogram of object distances from our car ($d = \sqrt{x^2 + z^2}$ in meters). What is the average distance of a detected car?
3. Print the average number of 3D LiDAR points per frame and plot a histogram of LiDAR reflectance intensity.

### Task 2: Project 3D LiDAR Points onto Camera Images
Using `parse_calib_file()` and `project_velo_to_image()` in the starter notebook:
1. Run projection on **5 different KITTI frames**.
2. Plot each RGB image with projected LiDAR dots drawn on top, **color-coded by distance** (close objects = red/yellow, far objects = blue).
3. Check visually: do the colored dots hug the outlines of cars, poles, and curbs cleanly?

### Task 3: Ground-Truth 3D Boxes + Bird's-Eye-View (BEV) Map
Each line in `label_2/*.txt` gives an object's 3D size `(h, w, l)`, center `(x, y, z)`, and heading angle `ry`:
1. Compute the 8 corners of each ground-truth 3D box and project them as wireframe cubes onto the 2D RGB image.
2. Draw a **Bird's-Eye-View (BEV)** top-down plot (`x` from -25m to +25m, `z` from 0m to 60m) showing the raw LiDAR point cloud plus oriented rectangles for every labeled vehicle.

---

## Stretch Goal (Optional)
* Load 1 sample from **nuScenes `v1.0-mini`** and project its 3D LiDAR sweep onto all 6 surround cameras.

---

## Completion Checklist
- [ ] Notebook runs top-to-bottom without errors in Colab or Kaggle.
- [ ] All 3 EDA plots are clearly labeled (axis titles + units).
- [ ] At least 3 frames show crisp LiDAR-on-Camera overlays + 3D boxes + BEV plots.
- [ ] Written 4–5 line reflection at the bottom of your notebook noting one real-world sensor limitation you observed (e.g., far-away cars having very few LiDAR points).
