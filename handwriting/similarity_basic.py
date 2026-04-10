import cv2
import numpy as np

# Load images
img1 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg", 0)
img2 = cv2.imread("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting2.jpeg", 0)

if img1 is None or img2 is None:
    print("❌ Image not found")
    exit()

# Resize to same size
img1 = cv2.resize(img1, (300, 300))
img2 = cv2.resize(img2, (300, 300))

# Edge detection
edges1 = cv2.Canny(img1, 100, 200)
edges2 = cv2.Canny(img2, 100, 200)

# Similarity calculation
diff = np.abs(edges1 - edges2)
score = 1 - (np.mean(diff) / 255)

print("Similarity Score:", round(score, 3))

if score > 0.7:
    print("✍️ Same handwriting")
else:
    print("❌ Different handwriting")