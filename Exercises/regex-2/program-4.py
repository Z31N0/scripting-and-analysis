# 4. Write a Python program to find all words starting with 'a' or 'e' in a given string. (ex: The following example creates an ArrayList with a capacity of 50 elements. Four elements are then added to the ArrayList and the ArrayList is trimmed accordingly.)
import re
text = "The following example creates an ArrayList with a capacity of 50 elements. Four elements are then added to the ArrayList and the ArrayList is trimmed accordingly."
pattern = r'\b[ae]\w+'
words = re.findall(pattern, text)

for word in words:
    print(word)