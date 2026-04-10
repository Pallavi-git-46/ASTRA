import cv2
from similarity_advanced import orb_similarity

pairs = [
    ("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg","C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg"),
    ("C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting1.jpeg","C:\\Users\\palla\\OneDrive\\Desktop\\ASTRA_Project\\data\\handwriting2.jpeg"),
]

for i, (p1, p2) in enumerate(pairs):
    img1 = cv2.imread(p1, 0)
    img2 = cv2.imread(p2, 0)

    score = orb_similarity(img1, img2)

    print(f"\nPair {i+1}:")
    print("Score:", round(score, 3))

    if score > 0.18:
        print("✍️ Same handwriting")
    else:
        print("❌ Different handwriting")