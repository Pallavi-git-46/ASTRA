import cv2
import pytesseract
import numpy as np

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img = cv2.imread(r"C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\rotation.jpeg")

if img is None:
    print(" Image not found")
    exit()

# -------- STEP 1: Resize (important for small text) --------
img = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)

# -------- STEP 2: Grayscale --------
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# -------- STEP 3: Adaptive Threshold --------
thresh = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    15, 3
)

# -------- STEP 4: Noise Cleaning --------
kernel = np.ones((2,2), np.uint8)
clean = cv2.morphologyEx(thresh, cv2.MORPH_CLOSE, kernel)

# -------- STEP 5: Rotation Fix --------
inv = cv2.bitwise_not(clean)
coords = np.column_stack(np.where(inv > 0))

angle = cv2.minAreaRect(coords)[-1]

if angle < -45:
    angle = 90 + angle
else:
    angle = angle

(h, w) = clean.shape[:2]
center = (w // 2, h // 2)

M = cv2.getRotationMatrix2D(center, angle, 1.0)
rotated = cv2.warpAffine(clean, M, (w, h),
                         flags=cv2.INTER_CUBIC,
                         borderMode=cv2.BORDER_REPLICATE)

# -------- STEP 6: OCR with config (IMPORTANT) --------
custom_config = r'--oem 3 --psm 6'
text = pytesseract.image_to_string(rotated, config=custom_config)

# -------- OUTPUT --------
print("\n--- FINAL OCR OUTPUT ---\n")
print(text)

# Save images for report
cv2.imwrite("day4_clean.png", clean)
cv2.imwrite("day4_rotated.png", rotated)

print("\n Images saved (check project folder)")