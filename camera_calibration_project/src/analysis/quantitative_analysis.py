import cv2
import numpy as np

def compute_reprojection_error(objpoints, imgpoints, rvecs, tvecs, camera_matrix, dist_coeffs):
    """
    Computes RMS reprojection error for quantitative accuracy evaluation.
    """
    total_error = 0
    total_points = 0

    for i in range(len(objpoints)):
        projected_points, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs)
        error = cv2.norm(imgpoints[i], projected_points, cv2.NORM_L2)
        total_error += error ** 2
        total_points += len(objpoints[i])

    rms = np.sqrt(total_error / total_points)
    print(f"[📊] Average Reprojection Error (RMS): {rms:.4f}")
    return rms
