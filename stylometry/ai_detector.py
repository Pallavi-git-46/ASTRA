import re
import numpy as np

def extract_features(text):
    # Sentence split
    sentences = re.split(r'[.!?]', text)
    sentences = [s.strip() for s in sentences if s.strip() != ""]

    # Sentence lengths
    lengths = [len(s.split()) for s in sentences]

    mean_len = np.mean(lengths)
    std_len = np.std(lengths)

    burstiness = std_len / mean_len if mean_len != 0 else 0

    # Lexical diversity
    words = text.lower().split()
    unique_words = len(set(words))
    total_words = len(words)

    lexical_diversity = unique_words / total_words if total_words != 0 else 0

    return burstiness, lexical_diversity


def ai_likelihood(text):
    burstiness, diversity = extract_features(text)

    # Normalize (simple logic)
    burstiness_score = 1 - burstiness      # lower burstiness → more AI
    diversity_score = 1 - diversity        # lower diversity → more AI

    # Combine scores
    ai_score = (burstiness_score + diversity_score) / 2

    return ai_score


# -------- TEST --------
text = """
Artificial intelligence is transforming industries. It improves efficiency.
It automates tasks. It enhances productivity.
"""

score = ai_likelihood(text)

print("AI Likelihood Score:", score)

if score > 0.5:
    print(" Likely AI-generated")
else:
    print(" Likely Human-written")