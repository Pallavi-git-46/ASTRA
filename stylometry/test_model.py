from final_model import ai_detector

# -------- TEST DATA --------

texts = [
    # AI-like
    "Artificial intelligence is transforming industries. It improves efficiency. It automates tasks.",

    # Human-like
    "I tried working on this project yesterday, but it didn’t go as planned. I had to fix multiple errors.",

    # Mixed
    "AI is useful. But sometimes I feel it gives very structured answers which feel unnatural."
]

# -------- TEST --------

for i, text in enumerate(texts):
    score = ai_detector(text)

    print(f"\nText {i+1}:")
    print(text)
    print("Score:", round(score, 3))

    if score > 0.5:
        print("→ 🤖 AI Generated")
    else:
        print("→ ✍️ Human Written")