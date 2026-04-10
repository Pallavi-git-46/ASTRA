from pdf2image import convert_from_path
import pytesseract
import cv2
import numpy as np

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Convert PDF to images
images = convert_from_path(r"C:\\Users\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\Pallavi.pdf", poppler_path=r"C:\\poppler-25.12.0\\Library\\bin")

for i, img in enumerate(images):
    img_np = np.array(img)

    gray = cv2.cvtColor(img_np, cv2.COLOR_BGR2GRAY)

    text = pytesseract.image_to_string(gray)

    print(f"\n--- Page {i+1} ---\n")
    print(text)