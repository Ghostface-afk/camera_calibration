# src/calibrations/detect_corners.py
import cv2
import numpy as np
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2]))

from src.utils.constants import CHESSBOARD_SIZE, DATA_DIR, CRITERIA

def detect_corners(image_paths=None, visualize=False):
    """
    Detect checkerboard corners from calibration images.
    """
    # --- Load images ---
    if image_paths is None:
        image_paths = sorted([
            str(p) for p in Path(DATA_DIR).glob("*")
            if p.suffix.lower() in [".jpg", ".jpeg", ".png"]
        ])

    # --- Prepare object points (3D world coordinates) ---
    objp = np.zeros((CHESSBOARD_SIZE[1] * CHESSBOARD_SIZE[0], 3), np.float32)
    objp[:, :2] = np.mgrid[0:CHESSBOARD_SIZE[0], 0:CHESSBOARD_SIZE[1]].T.reshape(-1, 2)

    objpoints = []  # 3D points in real-world space
    imgpoints = []  # 2D points in image plane
    img_shape = None

    # --- Process each image ---
    for p in image_paths:
        img = cv2.imread(p)
        if img is None:
            print(f"[❌] Could not read image: {p}")
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        ret, corners = cv2.findChessboardCorners(
            gray,
            CHESSBOARD_SIZE,
            cv2.CALIB_CB_ADAPTIVE_THRESH + cv2.CALIB_CB_NORMALIZE_IMAGE
        )

        if ret:
            print(f"[✅] Corners found in: {p}")
            corners_sub = cv2.cornerSubPix(gray, corners, (11, 11), (-1, -1), CRITERIA)
            objpoints.append(objp.copy())
            imgpoints.append(corners_sub.reshape(-1, 2))
            img_shape = gray.shape[::-1]

            if visualize:
                vis = img.copy()
                cv2.drawChessboardCorners(vis, CHESSBOARD_SIZE, corners_sub, ret)
                cv2.imshow("Corners", vis)
                cv2.waitKey(300)
        else:
            print(f"[⚠️] No corners found in: {p}")

    if visualize:
        cv2.destroyAllWindows()

    return objpoints, imgpoints, img_shape
