# Encryption program

import random
import string      # if you dont want to import strings you have to write every single character 
#                    in charc which you want to include in encryption  

# we used + bcz strings can be joined together by +
# As it is also known as string cancatination

chars = " " + string.punctuation + string.digits + string.ascii_letters

# print(chars)

chars = list(chars)    # crates a list of all elements in chars with an index
key = chars.copy()

random.shuffle(key)

# print(f"chars: {chars}")
# print(f"key  : {key}")

# ENCRYPT 

plain_text = input("Enter a message to encrypt: ")
cipher_text = ""

for letter in plain_text:
    index = chars.index(letter)
    cipher_text += key[index]

print(f"Original message : {plain_text}")
print(f"Encrypted message: {cipher_text}")     

# DECRYPT

cipher_text = input("Enter a message to decrypt: ")
plain_text = ""

for letter in cipher_text:
    index = key.index(letter)
    plain_text += chars[index]

print(f"Encrypted message: {cipher_text}")
print(f"Original message : {plain_text}")
