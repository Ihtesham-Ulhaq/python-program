# Iterables = An object/collection that can return its elements one at a time,
#             allowing it to be iterable over in a loop 
# 
# its a category, it includes every data storing collection which can be display its element in a 
# loop one by one like a list,tuple,set,dictionary etc

number = [1, 2, 3, 4, 5]     # list

for items in number:
    print(items)
    
print()

for items in reversed(number):
    print(items)
    
print()

for items in number:
    print(items,end="HELLO!")
    
print()

num = (1, 2, 3, 4, 5, 6, 7)    # tuple

for items in num:
    print(items)
    
print()

fruits = {"apple", "banana", "orange", "coconut"}

for fruit in fruits:        # sets cant be reversed like list or tuple and 
    print(fruit)            # its bcz they are unorganized
    
print()

name = "Muhammad sumbul"    # strings

for character in name:
    print(character)
    
print()

for character in name:
    print(character, end=" ")
    
print()
print()
print()

my_dictionary = {"A": 1, "B": 2, "C": 3, "D": 4, "E": 5}  # dictionary

for key in my_dictionary:
    print(key)
    
print()
print()

for values in my_dictionary.values():
    print(values)
    
print()

for key, values in my_dictionary.items():
    print(f"{key} = {values}")