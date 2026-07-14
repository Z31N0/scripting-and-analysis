# 1. Write a Python program that matches a word containing 'z', not at the start or end of the word. If a word is found, notify.
import re

text = "Zein is een zinji heeft Ryzen 5 aZb."
pattern = r'^[^zZ].*[zZ].*[^zZ]$'

text1 = re.findall(r'\b\w+\b', text)

for word in text1:
    if re.match(pattern, word):
        print(word)
