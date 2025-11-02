# --- Bree’s main area ---
# Perspective correction for docs/buildings
# src/transformation/rectify_perspective.py
import cv2
import numpy as np
from typing import Tuple

def warp_image(img, H, output_size: Tuple[int,int]):
    return cv2.warpPerspective(img, H, output_size, flags=cv2.INTER_LINEAR)

def auto_document_rectify(img, src_quad, dst_size):
    """
    src_quad: 4 points in image (clockwise or similar)
    dst_size: (width, height) desired output
    """
    dst_quad = np.array([[0,0], [dst_size[0]-1,0], [dst_size[0]-1,dst_size[1]-1], [0,dst_size[1]-1]], dtype=np.float32)
    H, _ = cv2.findHomography(np.array(src_quad, dtype=np.float32), dst_quad)
    return warp_image(img, H, dst_size)
