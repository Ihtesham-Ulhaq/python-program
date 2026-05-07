
# SET

fruits = {"apple", "orange", "banana", "coconut"}
#unordered so they change there index everytime program is executed
print(fruits)

print("---------------------------------------------")

for fruit in fruits:
    print(fruit)

print("-----------------------------")

print(len(fruits))      #prints length of set

print("------------------------------")

print("apple" in fruits)   # return true if the value is in set or for 
                           # all colectiions like set, tuple etc
                              
print("------------------------------------------")

fruits.add("Mango")      # adds at the end of set
print(fruits)

print("-------------------------------------")

fruits.remove("apple")  # removes the desired value from set
print(fruits)

print("------------------------------------")

fruits.pop()            # removes first element from set which is random
                        # As it changes everytime  
print(fruits)

print("--------------------------------")

fruits.clear()                     # clears the set
print(fruits) 


# use this to check all possible methods and attributes you can apply to a set

# print(dir(fruits))    

# use this to check all possible methods and attributes DESCRIPTION 
# you can apply to a set

# print(help(fruits))    