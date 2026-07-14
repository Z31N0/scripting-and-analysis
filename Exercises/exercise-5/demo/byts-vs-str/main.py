for i in range(256):
    print(i.to_bytes(1,"little"))


s = "Hello I am Shirin"
b = b"Hello I am Shirin"
assert(s.encode() == b)


s = "Hello I am Shirin😅"
print(s.encode()) #print the string byte encoding
# b = b"Hello I am Shirin😅" #Gives an error since "😅" is neither ASCII nor uses the escape sequence

print("😅".encode()) 
print(list("😅".encode()))


byte_encoded_url = b'https://factmyth.com/factoids/you-\xf0\x9f\x91\x8f-can-\xf0\x9f\x91\x8f-put-\xf0\x9f\x91\x8f-emojis-\xf0\x9f\x91\x8f-in-\xf0\x9f\x91\x8f-urls-\xf0\x9f\x91\x8f/'
print(byte_encoded_url.decode()) #prints the "utf8" decoded string representation of the byte