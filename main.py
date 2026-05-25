import cv2
import numpy as np

# Load image
img = cv2.imread("example (2).jpg")

# -----------------------------
# 1. Rotate image (e.g., 90°)
# -----------------------------
def rotate_image(image, angle):
    h, w = image.shape[:2]
    center = (w // 2, h // 2)
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    rotated = cv2.warpAffine(image, matrix, (w, h))
    return rotated

rotated = rotate_image(img, 90)

# -----------------------------
# 2. Brighten image
# -----------------------------
def brighten(image, value):
    # value > 0 brightens, value < 0 darkens
    hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)
    h, s, v = cv2.split(hsv)
    v = np.clip(v + value, 0, 255)
    bright = cv2.merge((h, s, v))
    return cv2.cvtColor(bright, cv2.COLOR_HSV2BGR)

brightened = brighten(rotated, 40)  # increase brightness

# -----------------------------
# 3. Crop image
# -----------------------------
def crop(image, x1, y1, x2, y2):
    return image[y1:y2, x1:x2]

# Example crop: center region
h, w = brightened.shape[:2]
crop_x1 = w // 4
crop_y1 = h // 4
crop_x2 = w - crop_x1
crop_y2 = h - crop_y1

cropped = crop(brightened, crop_x1, crop_y1, crop_x2, crop_y2)

# -----------------------------
# 4. Save results
# -----------------------------
cv2.imwrite("rotated.jpg", rotated)
cv2.imwrite("brightened.jpg", brightened)
cv2.imwrite("cropped.jpg", cropped)

print("Images saved successfully.")
