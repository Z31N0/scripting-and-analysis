# 5. Write a Python program that matches a string that has an a followed by zero or more b's
import re
test_strings = ["a", "ab", "abb", "abbb", "ac", "b", ""]
pattern = r'ab*'

for string in test_strings:
    if re.match(pattern, string):
        print(string)