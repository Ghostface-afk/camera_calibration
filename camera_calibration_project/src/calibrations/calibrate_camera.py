# Step 2: Implement Zhang’s method
# src/calibrations/calibrate_camera.py

import cv2
import numpy as np
from src.utils.constants import CHESSBOARD_SIZE, SQUARE_SIZE
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[2]))


def prepare_object_points(objpoints):
    """Generate 3D real-world points for each checkerboard corner set."""
    objp = np.zeros((CHESSBOARD_SIZE[0] * CHESSBOARD_SIZE[1], 3), np.float32)
    objp[:, :2] = np.mgrid[0:CHESSBOARD_SIZE[0], 0:CHESSBOARD_SIZE[1]].T.reshape(-1, 2)
    objp *= SQUARE_SIZE
    return [objp for _ in objpoints]

def calibrate(objpoints, imgpoints, image_size):
    """Run Zhang’s method for intrinsic/extrinsic parameter estimation."""
    ret, camera_matrix, dist_coeffs, rvecs, tvecs = cv2.calibrateCamera(
        objpoints, imgpoints, image_size, None, None
    )
    mean_error = np.sqrt(ret)
    return camera_matrix, dist_coeffs, rvecs, tvecs, mean_error
