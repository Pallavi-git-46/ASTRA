import cv2
import pytesseract

# Connect Tesseract
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# Load image
img = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\sample.png")

# Check image
if img is None:
    print("Image not found. Check path.")
    exit()

# Convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# Extract text
text = pytesseract.image_to_string(gray)

print(text)