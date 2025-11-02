import cv2
import numpy as np

def calibration_gui(camera_matrix, dist_coeffs, image_path):
    img = cv2.imread(image_path)
    if img is None:
        print("[❌] Image not found.")
        return

    def update(val):
        alpha = cv2.getTrackbarPos('Zoom', 'Undistort GUI') / 100
        new_camera_mtx, _ = cv2.getOptimalNewCameraMatrix(camera_matrix, dist_coeffs, (img.shape[1], img.shape[0]), alpha)
        dst = cv2.undistort(img, camera_matrix, dist_coeffs, None, new_camera_mtx)
        cv2.imshow('Undistort GUI', dst)

    cv2.namedWindow('Undistort GUI')
    cv2.createTrackbar('Zoom', 'Undistort GUI', 0, 100, update)
    update(0)
    cv2.waitKey(0)
    cv2.destroyAllWindows()
