from pathlib import Path
import cv2

DATA_DIR = Path("data/images")
CALIB_RESULTS = Path("outputs/calibration_results/calibration_data.npz")

CHESSBOARD_SIZE = (9, 6)
SQUARE_SIZE = 0.024  # 24mm = 0.024 meters

CRITERIA = (cv2.TERM_CRITERIA_EPS + cv2.TERM_CRITERIA_MAX_ITER, 30, 0.001)
