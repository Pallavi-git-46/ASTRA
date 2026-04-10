import cv2
import pytesseract
from stylometry.final_model import ai_detector
from handwriting.similarity_advanced import orb_similarity
from models.suspicion_score import calculate_suspicion


# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -------- INPUT --------
img_path = r"C:\Users\palla\OneDrive\Desktop\ASTRA_Project\data\sample.png"
img = cv2.imread(img_path)

if img is None:
    print("❌ Image not found")
    exit()

# -------- OCR --------
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
custom_config = r'--oem 3 --psm 6'
text = pytesseract.image_to_string(gray, config=custom_config)

print("\n--- EXTRACTED TEXT ---\n")
print(text)

# -------- AI DETECTION --------
ai_score = ai_detector(text)

print("\n--- AI DETECTION ---")
print("AI Score:", round(ai_score, 3))

if ai_score > 0.5:
    print("🤖 Likely AI Generated")
else:
    print("✍️ Likely Human Written")

# -------- HANDWRITING COMPARISON --------
img1 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg", 0)
img2 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting2.jpeg", 0)

if img1 is not None and img2 is not None:
    similarity = orb_similarity(img1, img2)

    print("\n--- HANDWRITING SIMILARITY ---")
    print("Similarity Score:", round(similarity, 3))

    if similarity > 0.18:
        print("✍️ Same handwriting")
    else:
        print("❌ Different handwriting")
else:
    print("\n(No handwriting comparison images provided)")

suspicion = calculate_suspicion(ai_score, similarity)
print("\n--- FINAL SUSPICION ---")
print("Score:", round(suspicion, 3))
# -------- FINAL SUSPICION --------
if img1 is not None and img2 is not None:
    suspicion = calculate_suspicion(ai_score, similarity)

    print("\n--- FINAL SUSPICION ---")
    print("Score:", round(suspicion, 3))

    if suspicion > 0.6:
        print("🚨 HIGH SUSPICION")
    elif suspicion > 0.4:
        print("⚠️ MEDIUM SUSPICION")
    else:
        print("✅ LOW SUSPICION")