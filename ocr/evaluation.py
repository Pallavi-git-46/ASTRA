import cv2
import pytesseract
import numpy as np
import Levenshtein

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img = cv2.imread(r"C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\sample.png")

if img is None:
    print("Image not found")
    exit()

# Preprocessing (reuse from Day 4)
img = cv2.resize(img, None, fx=1.5, fy=1.5, interpolation=cv2.INTER_CUBIC)
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

thresh = cv2.adaptiveThreshold(
    gray, 255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    15, 3
)

# OCR
custom_config = r'--oem 3 --psm 6'
predicted_text = pytesseract.image_to_string(thresh, config=custom_config)

# -------- GROUND TRUTH (YOU WRITE THIS) --------
actual_text = """
2.4 Identification of the Research Gap

While global and national studies on carbon
footprints are abundant, there is a distinct lack of
research that provides a comparative evaluation of
multiple ML models using high-resolution, recent
data specifically for Bengaluru (AI-Based_ Carbon
Footprint Prediction Models for Sustainable Smart
City Development, n.d.). Most existing literature
either focuses on single pollutants or utilizes broad
datasets that do not account for the specific temporal
patterns and local “lag features” (previous day AQI)
of the Bengaluru region (AI-Based Carbon Footprint
Prediction _Models_for_Sustainable_Smart_City
Development, n.d.; Neeraja et al., 2024). This study
bridges this gap by providing a detailed performance
comparison of four distinct ML paradigms to
identify the most efficient model for Bengaluru’s
transition toward a sustainable, carbon-neutral smart
city (AI-Based Carbon Footprint Prediction Models
for Sustainable Smart City Development, n.d.; Teng
et al., 2025).
"""

# -------- ACCURACY CALCULATION --------
distance = Levenshtein.distance(actual_text, predicted_text)
max_len = max(len(actual_text), len(predicted_text))

accuracy = (1 - distance / max_len) * 100

print("\n--- OCR OUTPUT ---\n")
print(predicted_text)

print("\n--- ACCURACY ---")
print(f"Accuracy: {accuracy:.2f}%")