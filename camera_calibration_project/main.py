# main.py
# Master script linking all modules for camera calibration pipeline
# Author: Lawrence (Group 6 Project)

import argparse
import numpy as np
import cv2
from src.calibrations.detect_corners import detect_corners
from src.calibrations.calibrate_camera import calibrate
from src.calibrations.compute_error import reprojection_error
from src.utils.constants import CALIB_RESULTS, DATA_DIR
from src.utils.file_utils import save_calibration
from src.analysis.plot_reproj_errors import plot_reprojection_errors
from src.calibrations.visualize_results import visualize_undistortion
from src.gui.calibration_gui import calibration_gui


def run_calibration(visualize=False):
    print("=== Step 1: Detecting checkerboard corners ===")
    objpoints, imgpoints, image_shape = detect_corners(visualize=visualize)

    if len(objpoints) == 0:
        raise RuntimeError(
            f"No valid checkerboard detections found.\n"
            f"Check folder: {DATA_DIR}\n"
            f"and verify CHESSBOARD_SIZE in src/utils/constants.py"
        )

    print(f"✅ Found corners in {len(objpoints)} images.")
    print("=== Step 2: Running Zhang’s Calibration ===")
    camera_matrix, dist_coeffs, rvecs, tvecs, rms = calibrate(objpoints, imgpoints, image_shape)

    print("\n=== Calibration Results ===")
    print("Camera Matrix (Intrinsic Parameters):\n", camera_matrix)
    print("\nDistortion Coefficients:\n", dist_coeffs.ravel())
    print(f"\nAverage Reprojection Error (RMS): {rms:.4f}")

    print("=== Step 3: Saving Calibration Data ===")
    save_calibration(
        CALIB_RESULTS, camera_matrix, dist_coeffs, rvecs, tvecs, rms, objpoints, imgpoints
    )
    print(f"📁 Calibration data saved at: {CALIB_RESULTS}")

    print("=== Step 4: Verifying Saved Calibration ===")
    data = np.load(CALIB_RESULTS)
    print("Loaded files:", data.files)

    print("=== Step 5: Visualizing Undistortion ===")
    visualize_undistortion("data/images/1.jpeg", camera_matrix, dist_coeffs)

    print("=== Step 6: Plotting Reprojection Error Graph ===")
    save_path = "outputs/calibration_results/reprojection_error_plot.png"
    plot_reprojection_errors(objpoints, imgpoints, rvecs, tvecs, camera_matrix, dist_coeffs, save_path=save_path)

    print("=== Step 7: Launching Interactive GUI ===")
    calibration_gui(camera_matrix, dist_coeffs, "data/images/1.jpeg")

    print("\n🎯 Calibration pipeline completed successfully!")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Camera Calibration using Zhang's Method")
    parser.add_argument("--visualize", action="store_true", help="Visualize corner detection on images")
    args = parser.parse_args()

    run_calibration(visualize=args.visualize)
