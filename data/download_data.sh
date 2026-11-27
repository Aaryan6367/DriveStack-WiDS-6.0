#!/usr/bin/env bash
set -e

TARGET=${1:-help}

mkdir -p data/raw/kitti_object/{image_2,velodyne,calib,label_2}
mkdir -p data/raw/kitti_tracking
mkdir -p data/raw/nuscenes

if [ "$TARGET" = "kitti_sample" ]; then
    echo "[DriveStack] Downloading 1-frame KITTI sample (image + calib) for quick sanity testing..."
    wget -q -O data/raw/kitti_object/image_2/000008.png https://raw.githubusercontent.com/yujiali/kitti-object-detection-eval/master/images/000008.png
    wget -q -O data/raw/kitti_object/calib/000008.txt https://raw.githubusercontent.com/yujiali/kitti-object-detection-eval/master/calib/000008.txt
    echo "Done! Saved to data/raw/kitti_object/"
elif [ "$TARGET" = "kitti_2d" ]; then
    echo "[DriveStack] Downloading Ultralytics KITTI 2D dataset (390.5 MB)..."
    wget -c -P data/raw https://github.com/ultralytics/assets/releases/download/v0.0.0/kitti.zip
    unzip -q -o data/raw/kitti.zip -d data/raw/kitti_2d
    echo "Done! Extracted to data/raw/kitti_2d/"
elif [ "$TARGET" = "nuscenes" ]; then
    echo "[DriveStack] Downloading nuScenes v1.0-mini (~4.0 GB)..."
    wget -c -P data/raw/nuscenes https://www.nuscenes.org/data/v1.0-mini.tgz
    echo "[DriveStack] Extracting nuScenes v1.0-mini..."
    tar -xf data/raw/nuscenes/v1.0-mini.tgz -C data/raw/nuscenes
    echo "Done! Ready at data/raw/nuscenes/"
else
    echo "Usage: bash data/download_data.sh [kitti_sample | kitti_2d | nuscenes]"
    echo "  kitti_sample : Downloads a tiny 1-frame KITTI image+calib test pair (Week 1 quick test)"
    echo "  kitti_2d     : Downloads Ultralytics 390.5 MB KITTI 2D dataset (Week 2)"
    echo "  nuscenes     : Downloads & extracts nuScenes v1.0-mini (~4 GB) (Week 4)"
fi
