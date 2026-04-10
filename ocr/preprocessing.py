import cv2
import pytesseract
import os

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img_path = r"C:\Users\palla\OneDrive\Desktop\ASTRA_Project\data\preprocessing.png"
img = cv2.imread(img_path)

# Safety check
if img is None:
    print("❌ Image not found. Check path.")
    exit()

# Step 1: Grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Step 2: Blur (reduce noise)
blur = cv2.GaussianBlur(gray, (5,5), 0)

# Step 3: Simple Threshold
_, thresh = cv2.threshold(blur, 150, 255, cv2.THRESH_BINARY)

# Step 4: Adaptive Threshold (better for real-world)
thresh2 = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
    cv2.THRESH_BINARY,
    11, 2
)

# OCR results
text_original = pytesseract.image_to_string(img)
text_thresh = pytesseract.image_to_string(thresh)
text_adaptive = pytesseract.image_to_string(thresh2)

# Print outputs
print("\n--- ORIGINAL OCR ---\n")
print(text_original)

print("\n--- SIMPLE THRESHOLD OCR ---\n")
print(text_thresh)

print("\n--- ADAPTIVE THRESHOLD OCR ---\n")
print(text_adaptive)

# Save processed images (important for project proof)
cv2.imwrite("output_gray.png", gray)
cv2.imwrite("output_thresh.png", thresh)
cv2.imwrite("output_adaptive.png", thresh2)

print("\n Processed images saved (check project folder)")