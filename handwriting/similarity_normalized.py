import cv2
import numpy as np

def preprocess(img):
    # Resize
    img = cv2.resize(img, (300, 300))

    # Blur (remove noise)
    img = cv2.GaussianBlur(img, (5,5), 0)

    # Threshold (make writing clear)
    _, img = cv2.threshold(img, 150, 255, cv2.THRESH_BINARY)

    return img


# Load images
img1 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg", 0)
img2 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting2.jpeg", 0)

if img1 is None or img2 is None:
    print("❌ Image not found")
    exit()

# Preprocess both images
img1 = preprocess(img1)
img2 = preprocess(img2)

# Edge detection
edges1 = cv2.Canny(img1, 100, 200)
edges2 = cv2.Canny(img2, 100, 200)

# Similarity
diff = np.abs(edges1 - edges2)
score = 1 - (np.mean(diff) / 255)

print("Similarity Score:", round(score, 3))

if score > 0.7:
    print("✍️ Same handwriting")
else:
    print("❌ Different handwriting")