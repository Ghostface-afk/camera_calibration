# Step 3: Compute reprojection error
# src/calibration/compute_error.py
import cv2
import numpy as np

def reprojection_error(objpoints, imgpoints, rvecs, tvecs, camera_matrix, dist_coeffs):
    total_error = 0
    total_points = 0
    for i in range(len(objpoints)):
        projected, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs)
        projected = projected.reshape(-1,2)
        error = cv2.norm(imgpoints[i], projected, cv2.NORM_L2)
        total_error += error**2
        total_points += len(objpoints[i])
    return (total_error / total_points)**0.5
