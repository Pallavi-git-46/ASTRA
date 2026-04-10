import re

# Sample multilingual text
text = """
Artificial intelligence is powerful. ಇದು ತುಂಬಾ ಉಪಯುಕ್ತವಾಗಿದೆ.
AI helps automation. यह बहुत उपयोगी है।
"""

# -------- CUSTOM SENTENCE TOKENIZER --------
sentences = re.split(r'[.!?।]', text)

# Remove empty sentences
sentences = [s.strip() for s in sentences if s.strip() != ""]

# -------- WORD TOKENIZER --------
word_counts = [len(s.split()) for s in sentences]

print("Sentences:")
for s in sentences:
    print("-", s)

print("\nWord counts:", word_counts)