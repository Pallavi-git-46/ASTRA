import streamlit as st
import cv2
import pytesseract
import numpy as np
from logger import save_log
from stylometry.final_model import ai_detector
from handwriting.similarity_advanced import orb_similarity
from models.suspicion_score import calculate_suspicion
from pdf_report import generate_pdf
import pandas as pd

# Tesseract path
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

st.title("📄 ASTRA - AI Assignment Detector")

# Upload main image
uploaded_file = st.file_uploader("Upload Assignment Image", type=["png", "jpg", "jpeg"])

# Upload handwriting samples
st.subheader("✍️ Handwriting Comparison (Optional)")
img1_file = st.file_uploader("Upload Handwriting Sample 1", type=["png", "jpg", "jpeg"])
img2_file = st.file_uploader("Upload Handwriting Sample 2", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # -------- READ MAIN IMAGE --------
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, 1)

    st.image(img, caption="Uploaded Assignment", use_column_width=True)

    # -------- OCR --------
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    text = pytesseract.image_to_string(gray)

    st.subheader("📝 Extracted Text")
    st.write(text)

    # -------- AI DETECTION --------
    ai_score = ai_detector(text)

    st.subheader("🤖 AI Detection")
    st.write(f"AI Score: {round(ai_score, 3)}")

    if ai_score > 0.5:
        st.error("Likely AI Generated 🤖")
    else:
        st.success("Likely Human Written ✍️")

    # -------- HANDWRITING --------
    similarity = 0  # default

    if img1_file is not None and img2_file is not None:
        file1 = np.asarray(bytearray(img1_file.read()), dtype=np.uint8)
        file2 = np.asarray(bytearray(img2_file.read()), dtype=np.uint8)

        img1 = cv2.imdecode(file1, 0)
        img2 = cv2.imdecode(file2, 0)

        similarity = orb_similarity(img1, img2)

        st.subheader("✍️ Handwriting Similarity")
        st.write(f"Similarity Score: {round(similarity, 3)}")

        if similarity > 0.18:
            st.success("Same Handwriting")
        else:
            st.error("Different Handwriting")

    # -------- SUSPICION SCORE --------
    suspicion = calculate_suspicion(ai_score, similarity)
    save_log(ai_score, similarity, suspicion)
    st.subheader("🚨 Final Suspicion Score")
    st.write(f"Score: {round(suspicion, 3)}")

    if suspicion > 0.6:
        st.error("HIGH SUSPICION 🚨")
    elif suspicion > 0.4:
        st.warning("MEDIUM SUSPICION ⚠️")
    else:
        st.success("LOW SUSPICION ✅")

    # -------- PDF GENERATION --------
    generate_pdf(text, ai_score, similarity, suspicion)

    # -------- DOWNLOAD BUTTON --------
    with open("report.pdf", "rb") as f:
        pdf_bytes = f.read()

    st.download_button(
        label="📄 Download Report",
        data=pdf_bytes,
        file_name="ASTRA_Report.pdf",
        mime="application/pdf"
    )
    st.subheader("📊 Previous Analysis History")

try:
    with open("history.log", "r") as f:
        logs = f.read()

    st.text(logs)

except FileNotFoundError:
    st.write("No history available yet.")
# -------- CHART --------
st.subheader("📊 Score Visualization")

data = {
    "Metric": ["AI Score", "Handwriting Similarity", "Suspicion Score"],
    "Value": [ai_score, similarity, suspicion]
}

df = pd.DataFrame(data)

st.bar_chart(df.set_index("Metric"))
col1, col2, col3 = st.columns(3)

col1.metric("AI Score", round(ai_score, 3))
col2.metric("Handwriting", round(similarity, 3))
col3.metric("Suspicion", round(suspicion, 3))