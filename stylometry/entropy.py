import re
import math
from collections import Counter

def calculate_entropy(text):
    # Clean text
    words = re.findall(r'\b\w+\b', text.lower())

    total_words = len(words)

    if total_words == 0:
        return 0

    word_counts = Counter(words)

    entropy = 0

    for count in word_counts.values():
        p = count / total_words
        entropy -= p * math.log2(p)

    return entropy


# -------- TEST --------
text = """
AI is powerful. AI is useful. AI helps automation.
Automation improves efficiency. Efficiency is important.
"""

entropy = calculate_entropy(text)

print("Entropy:", entropy)