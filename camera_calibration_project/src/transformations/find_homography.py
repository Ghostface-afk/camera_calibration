# --- Bree’s main area ---
# Homography estimation
# src/transformation/find_homography.py

import cv2
import numpy as np

def compute_homography(src_points, dst_points):
    H, mask = cv2.findHomography(src_points, dst_points, cv2.RANSAC)
    return H

def warp_image(image, H, output_size):
    warped = cv2.warpPerspective(image, H, output_size)
    return warped
