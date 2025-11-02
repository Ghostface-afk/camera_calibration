# src/utils/interactive_undistort.py
import cv2
import numpy as np
from pathlib import Path
import numpy as np

def nothing(x):
    pass

def interactive_undistort(image_path, calib_path="outputs/calibration_results/calibration_data.npz"):
    data = np.load(calib_path)
    K = data["camera_matrix"]
    D = data["dist_coeffs"]

    img = cv2.imread(str(image_path))
    if img is None:
        raise FileNotFoundError(image_path)

    h, w = img.shape[:2]

    cv2.namedWindow("Undistort")
    # alpha slider 0-100 -> 0.0 - 1.0
    cv2.createTrackbar("alpha_x100", "Undistort", 0, 100, nothing)
    # focal scale 50-150 (%) to scale fx,fy
    cv2.createTrackbar("f_scale", "Undistort", 100, 200, nothing)

    while True:
        alpha = cv2.getTrackbarPos("alpha_x100", "Undistort") / 100.0
        fscale = cv2.getTrackbarPos("f_scale", "Undistort") / 100.0

        # modify camera matrix by scaling focal lengths
        K_mod = K.copy().astype(np.float64)
        K_mod[0,0] *= fscale
        K_mod[1,1] *= fscale

        newK, roi = cv2.getOptimalNewCameraMatrix(K_mod, D, (w,h), alpha, (w,h))
        undist = cv2.undistort(img, K_mod, D, None, newK)

        vis = np.hstack((cv2.resize(img, (w//2, h//2)), cv2.resize(undist, (w//2, h//2))))
        cv2.imshow("Undistort", vis)

        key = cv2.waitKey(50) & 0xFF
        if key == 27:  # Esc -> exit
            break

    cv2.destroyAllWindows()

if __name__ == "__main__":
    import sys
    image = sys.argv[1] if len(sys.argv) > 1 else "data/images/1.jpeg"
    interactive_undistort(image)
