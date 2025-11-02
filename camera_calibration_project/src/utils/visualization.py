# --- Shared helpers ---
# Draw corners, side-by-side comparison
# src/utils/visualization.py
"""
Visualization utilities for camera calibration and geometric transformations.
Includes functions for drawing detected corners, showing comparisons,
and plotting reprojection errors.
"""

import cv2
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# 1️⃣ Draw detected checkerboard corners
def draw_corners(image, corners, pattern_size, output_path=None):
    """
    Draw detected corners on an image and optionally save it.

    Args:
        image (np.ndarray): Original image.
        corners (np.ndarray): Detected corner coordinates.
        pattern_size (tuple): Checkerboard pattern (cols, rows).
        output_path (str, optional): Path to save the visualized image.

    Returns:
        np.ndarray: Image with drawn corners.
    """
    vis = image.copy()
    cv2.drawChessboardCorners(vis, pattern_size, corners, True)

    if output_path:
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        cv2.imwrite(str(output_path), vis)
        print(f"[INFO] Saved visualization to: {output_path}")

    return vis


# 2️⃣ Show two images side-by-side for comparison
def show_side_by_side(img1, img2, title1="Original", title2="Processed", save_path=None):
    """
    Display two images side by side (e.g., original vs undistorted).

    Args:
        img1 (np.ndarray): First image.
        img2 (np.ndarray): Second image.
        title1 (str): Title for the first image.
        title2 (str): Title for the second image.
        save_path (str, optional): If given, saves the figure.
    """
    fig, ax = plt.subplots(1, 2, figsize=(12, 6))

    ax[0].imshow(cv2.cvtColor(img1, cv2.COLOR_BGR2RGB))
    ax[0].set_title(title1)
    ax[0].axis("off")

    ax[1].imshow(cv2.cvtColor(img2, cv2.COLOR_BGR2RGB))
    ax[1].set_title(title2)
    ax[1].axis("off")

    plt.tight_layout()

    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300)
        print(f"[INFO] Saved comparison to: {save_path}")

    plt.show()


# 3️⃣ Plot reprojection error per image
def plot_reprojection_errors(errors, save_path=None):
    """
    Plot reprojection error for each calibration image.

    Args:
        errors (list[float]): List of reprojection errors per image.
        save_path (str, optional): If provided, saves the figure.
    """
    plt.figure(figsize=(8, 4))
    plt.plot(errors, marker='o', linestyle='-', color='blue')
    plt.title("Reprojection Error per Calibration Image")
    plt.xlabel("Image Index")
    plt.ylabel("Error (pixels)")
    plt.grid(True)
    plt.tight_layout()

    if save_path:
        Path(save_path).parent.mkdir(parents=True, exist_ok=True)
        plt.savefig(save_path, dpi=300)
        print(f"[INFO] Saved reprojection error plot to: {save_path}")

    plt.show()


# 4️⃣ Visualize undistortion results
def visualize_undistortion(original, undistorted, save_path=None):
    """
    Compare original and undistorted images.

    Args:
        original (np.ndarray): Original distorted image.
        undistorted (np.ndarray): Corrected undistorted image.
        save_path (str, optional): Path to save visualization.
    """
    show_side_by_side(original, undistorted, "Original", "Undistorted", save_path)


# 5️⃣ Visualize perspective rectification results
def visualize_rectification(original, rectified, save_path=None):
    """
    Compare original and rectified (homography-corrected) images.

    Args:
        original (np.ndarray): Original input image.
        rectified (np.ndarray): Rectified/warped image.
        save_path (str, optional): Path to save visualization.
    """
    show_side_by_side(original, rectified, "Original", "Rectified", save_path)
