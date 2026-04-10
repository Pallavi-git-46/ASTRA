import re
import numpy as np
import math
from collections import Counter

# -------- FEATURE FUNCTIONS --------

def get_sentence_features(text):
    sentences = re.split(r'[.!?]', text)
    sentences = [s.strip() for s in sentences if s.strip() != ""]

    lengths = [len(s.split()) for s in sentences]

    mean_len = np.mean(lengths) if lengths else 0
    std_len = np.std(lengths) if lengths else 0

    burstiness = std_len / mean_len if mean_len != 0 else 0

    return burstiness


def get_lexical_diversity(text):
    words = re.findall(r'\b\w+\b', text.lower())
    total = len(words)

    if total == 0:
        return 0

    unique = len(set(words))
    return unique / total


def get_repetition(text):
    words = re.findall(r'\b\w+\b', text.lower())
    total = len(words)

    counts = Counter(words)
    repeated = sum(c for c in counts.values() if c > 1)

    return repeated / total if total != 0 else 0


def get_entropy(text):
    words = re.findall(r'\b\w+\b', text.lower())
    total = len(words)

    if total == 0:
        return 0

    counts = Counter(words)

    entropy = 0
    for c in counts.values():
        p = c / total
        entropy -= p * math.log2(p)

    return entropy


# -------- FINAL MODEL --------

def ai_detector(text):
    burstiness = get_sentence_features(text)
    diversity = get_lexical_diversity(text)
    repetition = get_repetition(text)
    entropy = get_entropy(text)

    # Normalize logic
    score = (
        (1 - burstiness) * 0.3 +
        (1 - diversity) * 0.3 +
        repetition * 0.2 +
        (1 / (entropy + 1)) * 0.2
    )

    return score


# -------- TEST --------

text = """
Artificial intelligence is transforming industries. It improves efficiency.
It automates tasks. It enhances productivity.
"""

score = ai_detector(text)

print("AI Score:", score)

if score > 0.5:
    print(" AI Generated")
else:
    print(" Human Written")