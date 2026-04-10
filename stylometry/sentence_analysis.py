import nltk
import numpy as np

# Download required data
nltk.download('punkt')
nltk.download('punkt_tab')

from nltk.tokenize import sent_tokenize

text = """
Artificial intelligence is changing the world. It helps automate tasks.
It improves efficiency. Many industries are using AI today.
"""

sentences = sent_tokenize(text)

lengths = [len(s.split()) for s in sentences]

mean_len = np.mean(lengths)
std_len = np.std(lengths)

burstiness = std_len / mean_len if mean_len != 0 else 0

print("Sentences:", sentences)
print("Lengths:", lengths)
print("Mean:", mean_len)
print("Std Dev:", std_len)
print("Burstiness:", burstiness)