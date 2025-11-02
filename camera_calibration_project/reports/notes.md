# 📁 OVERVIEW: What Each Main Folder Does

Your project has three main functional folders inside `src/`:

```
src/
├── calibration/
├── transformation/
└── utils/
```

Each of these folders plays a **different role** in the camera calibration pipeline.

---

## 🎯 1. `calibration/` — *Where we “learn” the camera’s properties*

### 🧠 **Purpose:**

This folder handles the **mathematical and geometric process** of calibrating the camera — that is, discovering how the camera maps 3D points in the real world to 2D pixels in an image.

It’s where the **Zhang’s method** logic lives.

### 🧩 **Main Functions Inside:**

| File                  | What It Does                                                                              |
| --------------------- | ----------------------------------------------------------------------------------------- |
| `detect_corners.py`   | Finds the inner corner points in the checkerboard calibration images.                     |
| `calibrate_camera.py` | Implements Zhang’s method to compute intrinsic (fx, fy, cx, cy) and extrinsic parameters. |
| `compute_error.py`    | Measures reprojection error — how accurate the calibration is.                            |

### 🧭 **Summary:**

This folder → *teaches your program how the camera “sees.”*
After this step, you’ll know:

* The focal length (fx, fy)
* The principal point (cx, cy)
* The distortion coefficients (k1, k2, p1, p2, etc.)

---

## 🧮 2. `transformation/` — *Where we “fix” or “transform” images using calibration data*

### 🧠 **Purpose:**

After the camera is calibrated, this folder applies **geometric corrections** to images — fixing distortion and correcting perspective.

This is where the system actually *uses* the learned calibration results.

### 🧩 **Main Functions Inside:**

| File                     | What It Does                                                                   |
| ------------------------ | ------------------------------------------------------------------------------ |
| `undistort_image.py`     | Removes lens distortion (barrel/pincushion).                                   |
| `find_homography.py`     | Finds the transformation between two planes (e.g., tilted vs top-down view).   |
| `rectify_perspective.py` | Warps an image using the homography matrix to make it look “flat” and aligned. |

### 🧭 **Summary:**

This folder → *applies geometric corrections.*
After calibration, the transformation folder produces clean, rectified, or undistorted images.

---

## 🧰 3. `utils/` — *Shared helper tools for the whole project*

### 🧠 **Purpose:**

This folder contains **supporting scripts** that don’t directly perform calibration or transformation, but make everything easier, reusable, and organized.

### 🧩 **Main Functions Inside:**

| File               | What It Does                                                                                 |
| ------------------ | -------------------------------------------------------------------------------------------- |
| `file_utils.py`    | Handles saving/loading calibration data, images, or `.npy` files.                            |
| `visualization.py` | Displays images, draws corners, and shows before/after comparisons.                          |
| `constants.py`     | Stores global settings (checkerboard size, data paths, etc.) so all modules stay consistent. |

### 🧭 **Summary:**

This folder → *supports and connects everything else.*
It ensures calibration and transformation modules have shared constants, paths, and reusable functions.

---

## 🧩 Overall Relationship

Here’s how the three folders interact:

```
           [utils/]
             ↑
             │
             │ (provides constants, visualization, file tools)
             │
[calibration/] ───→ produces camera parameters (K, distortion)
       ↓
       ↓
[transformation/] ─→ uses those parameters to fix or transform images
```

---

### 🔁 In simple words:

| Folder            | Analogy          | What It Does                                               |
| ----------------- | ---------------- | ---------------------------------------------------------- |
| `calibration/`    | "Learning" phase | Teaches the system how the camera sees the world           |
| `transformation/` | "Fixing" phase   | Uses calibration results to correct or warp images         |
| `utils/`          | "Toolbox"        | Provides shared constants, saving, and visualization tools |

Perfect ✅ — let’s now go **step-by-step through how `main.py` connects the three folders** (`calibration/`, `transformation/`, and `utils/`) so you see the *flow of communication* in the whole project.

---

## 🧠 BIG PICTURE FLOW

Your `main.py` is like the **director** of the project — it doesn’t do the heavy lifting, but it **calls the right scripts in the right order**.

Here’s the full flow:

```
📷 Input images  →  calibration/  →  utils/  →  transformation/  →  visualization/
```

Let’s break this down clearly 👇

---

## 1️⃣ Importing Dependencies from Each Folder

At the top of `main.py`, you’ll usually see imports like:

```python
# main.py
from calibration.detect_corners import detect_checkerboard_corners
from calibration.calibrate_camera import calibrate_camera
from calibration.compute_error import compute_reprojection_error

from transformation.undistort_image import undistort
from transformation.find_homography import find_homography
from transformation.rectify_perspective import rectify_image

from utils.constants import CHECKERBOARD_SIZE, CALIBRATION_IMAGES_PATH, OUTPUT_PATH
from utils.file_utils import save_calibration_data, load_images
from utils.visualization import show_comparison
```

✅ Each folder contributes a piece of the pipeline.

---

## 2️⃣ Step-by-Step Data Flow

### 🟩 Step 1: Load calibration images (from `utils/file_utils.py`)

```python
images = load_images(CALIBRATION_IMAGES_PATH)
```

* Reads all the checkerboard photos from your `/data/calibration_images/` folder.
* Returns a list of OpenCV images ready for processing.

---

### 🟩 Step 2: Detect corners (from `calibration/detect_corners.py`)

```python
object_points, image_points = detect_checkerboard_corners(images, CHECKERBOARD_SIZE)
```

* Finds checkerboard corners in each image.
* Returns:

  * `object_points`: 3D real-world coordinates.
  * `image_points`: 2D pixel coordinates in the images.

---

### 🟩 Step 3: Calibrate camera (from `calibration/calibrate_camera.py`)

```python
camera_matrix, dist_coeffs, rvecs, tvecs = calibrate_camera(object_points, image_points, images)
```

* Uses Zhang’s method to compute:

  * Intrinsic parameters (camera matrix `K`)
  * Distortion coefficients (`dist_coeffs`)
  * Extrinsic parameters (rotation and translation vectors)

---

### 🟩 Step 4: Compute reprojection error (from `calibration/compute_error.py`)

```python
mean_error = compute_reprojection_error(object_points, image_points, rvecs, tvecs, camera_matrix, dist_coeffs)
print("Mean Reprojection Error:", mean_error)
```

* Validates the accuracy of the calibration process.

---

### 🟩 Step 5: Save calibration results (from `utils/file_utils.py`)

```python
save_calibration_data(camera_matrix, dist_coeffs, OUTPUT_PATH)
```

* Saves the results (e.g. `.npy` or `.yaml` files) for future use.
* This way, you don’t have to recalibrate every time.

---

### 🟩 Step 6: Undistort an image (from `transformation/undistort_image.py`)

```python
undistorted = undistort(images[0], camera_matrix, dist_coeffs)
```

* Removes barrel/pincushion distortion using OpenCV’s `cv2.undistort()`.

---

### 🟩 Step 7: Find homography and rectify (from `transformation/`)

```python
H = find_homography(src_points, dst_points)
rectified = rectify_image(undistorted, H)
```

* Uses the homography matrix `H` to correct the perspective of tilted images (e.g., a document or wall).

---

### 🟩 Step 8: Visualize results (from `utils/visualization.py`)

```python
show_comparison(images[0], undistorted, title1="Original", title2="Undistorted")
```

* Displays before/after comparison to verify the calibration visually.

---

## 3️⃣ Summary of How They Communicate
| Step | Source Folder    | Input                     | Output                      | Next Step |
| ---- | ---------------- | ------------------------- | --------------------------- | --------- |
| 1    | `utils`          | Image path                | List of images              | 2         |
| 2    | `calibration`    | Images                    | Corner points               | 3         |
| 3    | `calibration`    | Corner points             | Camera matrix & distortion  | 4         |
| 4    | `calibration`    | Camera params             | Reprojection error          | 5         |
| 5    | `utils`          | Camera params             | Saved `.npy` files          | 6         |
| 6    | `transformation` | Images & calibration data | Undistorted images          | 7         |
| 7    | `transformation` | Undistorted images        | Rectified (top-down) images | 8         |
| 8    | `utils`          | All images                | Plots & comparisons         | —         |

---

## 4️⃣ Where the Pictures Go

| Folder                       | Purpose                                            |
| ---------------------------- | -------------------------------------------------- |
| `/data/calibration_images/`  | Original checkerboard photos used for calibration. |
| `/data/test_images/`         | Images used to test undistortion or rectification. |
| `/outputs/`                  | Stores undistorted and rectified results.          |
| `/outputs/calibration_data/` | Stores saved camera parameters and error values.   |

Example:

```
project/
│
├── data/
│   ├── calibration_images/
│   └── test_images/
│
├── outputs/
│   ├── undistorted/
│   ├── rectified/
│   └── calibration_data/
│
└── src/
    ├── calibration/
    ├── transformation/
    └── utils/
```

---

## 5️⃣ Overall Communication Map

```
                    +------------------------+
                    |       main.py          |
                    +-----------+------------+
                                |
     +--------------------------+--------------------------+
     |                          |                          |
[calibration/]           [transformation/]           [utils/]
     |                          |                          |
 detect corners → calibrate → compute error → undistort → rectify → visualize
```

---

Would you like me to show you a **full example `main.py` script** that ties all these together — so you can literally run and test it step by step?
