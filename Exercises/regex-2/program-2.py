# 2. Write a Python program to remove leading zeros from an IP address
import re

def remove_leading_zeros(ip):
    # \1 Matches the results of a capture group
    return re.sub(r'\b0+(\d)', r'\1', ip)

print(remove_leading_zeros("192.00168.005.012"))