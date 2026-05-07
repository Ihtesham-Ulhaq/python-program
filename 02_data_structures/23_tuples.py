

# TUPLE

fruits = ("apple", "orange", "banana", "coconut", "coconut")

print(fruits)

print("---------------------------------------------")

for fruit in fruits:
    print(fruit)

print("-----------------------------")

print(len(fruits))      #prints length of Tuple

print("------------------------------")

print("apple" in fruits)   # return true if the value is in tuple or for 
                           # all colectiions like set, list etc
                    
print("--------------------------------")

print(fruits.index("orange"))       # gives the index of element in tuple


print("--------------------------------")

print(fruits.count("coconut"))        # count the number of elements it appears in a tuple



print("--------------------------------")

fruits.clear()                     # clears the set
print(fruits) 


# use this to check all possible methods and attributes you can apply to a Tuple

# print(dir(fruits))    

# use this to check all possible methods and attributes DESCRIPTION 
# you can apply to a Tuple

# print(help(fruits))    