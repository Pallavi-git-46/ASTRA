import re
from collections import Counter

def repetition_score(text):
    # Clean text
    words = re.findall(r'\b\w+\b', text.lower())

    total_words = len(words)

    # Count frequency
    word_counts = Counter(words)

    # Count repeated words
    repeated = sum(count for count in word_counts.values() if count > 1)

    score = repeated / total_words if total_words != 0 else 0

    return score


# -------- TEST --------
text = """
AI is powerful. AI is useful. AI helps automation.
Automation improves efficiency. Efficiency is important.
"""

score = repetition_score(text)

print("Repetition Score:", score)