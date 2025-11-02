# src/utils/file_utils.py
import numpy as np
import os

def save_calibration(path, camera_matrix, dist_coeffs, rvecs, tvecs, rms, objpoints, imgpoints):
    # Convert Path object to string
    if hasattr(path, "as_posix"):
        path_str = path.as_posix()
    else:
        path_str = str(path)

    # Ensure directory exists
    os.makedirs(os.path.dirname(path_str), exist_ok=True)

    # Save calibration
    np.savez(path_str,
             camera_matrix=camera_matrix,
             dist_coeffs=dist_coeffs,
             rvecs=rvecs,
             tvecs=tvecs,
             rms=rms,
             objpoints=objpoints,
             imgpoints=imgpoints)

    print(f"📁 Calibration data saved at: {path}")
