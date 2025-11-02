from pathlib import Path
import cv2

images = list(Path("data/images").glob("*"))
print("Found", len(images), "images.")
for img_path in images:
    img = cv2.imread(str(img_path))
    print(img_path, "->", "Loaded" if img is not None else "NOT FOUND")
