import cv2
import pytesseract
from stylometry.final_model import ai_detector
from handwriting.similarity_advanced import orb_similarity
from models.suspicion_score import calculate_suspicion

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------- INPUT --------
img_path = "data/sample.png"
img = cv2.imread(img_path)

if img is None:
    print("❌ Image not found")
    exit()

# OCR
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
text = pytesseract.image_to_string(gray)

# AI Detection
ai_score = ai_detector(text)

# Handwriting
img1 = cv2.imread("data/handwriting1.jpeg", 0)
img2 = cv2.imread("data/handwriting2.jpeg", 0)

similarity = 0
if img1 is not None and img2 is not None:
    similarity = orb_similarity(img1, img2)

# Suspicion
suspicion = calculate_suspicion(ai_score, similarity)

# -------- SAVE REPORT --------
with open("report.txt", "w", encoding="utf-8") as f:
    f.write("ASTRA REPORT\n\n")

    f.write("Extracted Text:\n")
    f.write(text + "\n\n")

    f.write(f"AI Score: {round(ai_score, 3)}\n")
    f.write(f"Handwriting Similarity: {round(similarity, 3)}\n")
    f.write(f"Suspicion Score: {round(suspicion, 3)}\n\n")

    if suspicion > 0.6:
        f.write("Final Result: HIGH SUSPICION 🚨\n")
    elif suspicion > 0.4:
        f.write("Final Result: MEDIUM SUSPICION ⚠️\n")
    else:
        f.write("Final Result: LOW SUSPICION ✅\n")

print("✅ Report generated: report.txt")
from pdf_report import generate_pdf

generate_pdf(text, ai_score, similarity, suspicion)