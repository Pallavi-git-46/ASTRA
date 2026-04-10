import os
import cv2
import pytesseract
from stylometry.final_model import ai_detector

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

folder = "data/test_cases"

for file in os.listdir(folder):
    if file.endswith((".png", ".jpg", ".jpeg")):
        path = os.path.join(folder, file)

        print(f"\nProcessing: {file}")

        img = cv2.imread(path)

        if img is None:
            print("❌ Image not found")
            continue

        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        text = pytesseract.image_to_string(gray)

        ai_score = ai_detector(text)

        print("AI Score:", round(ai_score, 3))

        if ai_score > 0.5:
            print("🤖 AI Generated")
        else:
            print("✍️ Human Written")