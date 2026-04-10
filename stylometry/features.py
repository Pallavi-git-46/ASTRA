import re
import numpy as np

# Sample text
text = """
Artificial intelligence is changing the world. It helps automate tasks.
AI improves efficiency. AI is used in many industries.
"""

# -------- SENTENCE TOKENIZATION --------
sentences = re.split(r'[.!?]', text)
sentences = [s.strip() for s in sentences if s.strip() != ""]

# -------- SENTENCE LENGTHS --------
lengths = [len(s.split()) for s in sentences]

mean_len = np.mean(lengths)
std_len = np.std(lengths)

burstiness = std_len / mean_len if mean_len != 0 else 0

# -------- LEXICAL DIVERSITY --------
words = text.lower().split()
unique_words = len(set(words))
total_words = len(words)

lexical_diversity = unique_words / total_words if total_words != 0 else 0

# -------- OUTPUT --------
print("Sentences:", sentences)
print("Lengths:", lengths)
print("Mean:", mean_len)
print("Std Dev:", std_len)
print("Burstiness:", burstiness)
print("Lexical Diversity:", lexical_diversity)