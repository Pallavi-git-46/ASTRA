import cv2

def orb_similarity(img1, img2):
    # Resize
    img1 = cv2.resize(img1, (300, 300))
    img2 = cv2.resize(img2, (300, 300))

    # Improve contrast
    img1 = cv2.equalizeHist(img1)
    img2 = cv2.equalizeHist(img2)

    # ORB
    orb = cv2.ORB_create(nfeatures=1000)

    kp1, des1 = orb.detectAndCompute(img1, None)
    kp2, des2 = orb.detectAndCompute(img2, None)

    if des1 is None or des2 is None:
        return 0

    # Matcher
    bf = cv2.BFMatcher(cv2.NORM_HAMMING, crossCheck=True)
    matches = bf.match(des1, des2)

    # Score
    score = len(matches) / max(len(kp1), len(kp2)) if max(len(kp1), len(kp2)) != 0 else 0

    return score