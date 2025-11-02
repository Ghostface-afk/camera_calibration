# src/analysis/plot_reproj_errors.py
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

def plot_reprojection_errors(objpoints, imgpoints, rvecs, tvecs, camera_matrix, dist_coeffs, save_path=None):
    """
    Computes and plots per-image reprojection errors.
    If save_path is provided, saves the plot as a PNG file.
    """
    errors = []

    for i in range(len(objpoints)):
        projected, _ = cv2.projectPoints(objpoints[i], rvecs[i], tvecs[i], camera_matrix, dist_coeffs)
        error = cv2.norm(imgpoints[i], projected, cv2.NORM_L2) / len(projected)
        errors.append(error)

    errors = np.array(errors)
    mean_error = np.mean(errors)
    std_error = np.std(errors)

    print(f"[📉] Mean Reprojection Error: {mean_error:.4f} px")
    print(f"[📉] Std Deviation of Error: {std_error:.4f} px")

    # Plotting
    plt.figure(figsize=(8, 4))
    plt.plot(range(1, len(errors) + 1), errors, 'o-', color='blue', label='Per-image error')
    plt.axhline(mean_error, color='red', linestyle='--', label=f'Mean = {mean_error:.3f}')
    plt.xlabel('Image Index')
    plt.ylabel('Reprojection Error (pixels)')
    plt.title('Per-image Reprojection Error Distribution')
    plt.legend()
    plt.grid(True)
    plt.tight_layout()

    # Save plot if path is given
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path)
        print(f"[💾] Error plot saved to: {save_path}")

    # Show plot interactively
    plt.show()

    return mean_error, std_error
