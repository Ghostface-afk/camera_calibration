# --- Bree’s main area ---
# Lens distortion correction
# src/transformation/undistort_image.py
import cv2
import numpy as np

def undistort(img, camera_matrix, dist_coeffs, alpha=0.0):
    """
    alpha: 0 => crop, 1 => keep all pixels (may add black regions)
    """
    h, w = img.shape[:2]
    new_camera_mtx, roi = cv2.getOptimalNewCameraMatrix(camera_matrix, dist_coeffs, (w,h), alpha)
    undistorted = cv2.undistort(img, camera_matrix, dist_coeffs, None, new_camera_mtx)
    x, y, w2, h2 = roi
    if roi != (0,0,0,0):
        undistorted = undistorted[y:y+h2, x:x+w2]
    return undistorted, new_camera_mtx, roi
