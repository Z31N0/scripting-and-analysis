# 3. Write a Python program to search some literals strings in a string. Go to the editor Sample text : 'The quick brown fox jumps over the lazy dog.' Searched words : 'fox', 'dog', 'horse'
import re
text = 'The quick brown fox jumps over the lazy dog.'
searched_word = ('fox', 'dog', 'horse')

for word in searched_word:
    if re.search(word, text):
        print(f"Word '{word}' found in the text")