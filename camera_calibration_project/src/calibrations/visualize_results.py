import cv2
import numpy as np

def visualize_undistortion(image_path, camera_matrix, dist_coeffs):
    img = cv2.imread(image_path)
    if img is None:
        print(f"[❌] Cannot read {image_path}")
        return

    h, w = img.shape[:2]
    new_camera_mtx, _ = cv2.getOptimalNewCameraMatrix(camera_matrix, dist_coeffs, (w, h), 1)
    undistorted = cv2.undistort(img, camera_matrix, dist_coeffs, None, new_camera_mtx)

    cv2.imshow("Original vs Undistorted", np.hstack((img, undistorted)))
    cv2.waitKey(0)
    cv2.destroyAllWindows()
