# collection = single 'variable' used to store multiple values
#    List  = [] ordered and unchangeable. Duplicates OK 
#    Set   = {} unordered and immutable, but Add/remove OK.NO duplicates
#    Tuple = () ordered and unchangeable. Duplicates OK. FASTER

#LISTS

fruits = ["apple", "orange", "banana", "coconut"]

print(fruits)
# value are stored as index where 0 = apple, 1 = orange etc
print(fruits[0])
print(fruits[0:3])    #[start:end:step] same from string indexing
print(fruits[::2])
print(fruits[::-1])

print("---------------------------------------------")

for fruit in fruits:
    print(fruit)

print("-----------------------------")

print(len(fruits))      #prints length of list

print("------------------------------")

print("apple" in fruits)   # return true if the value is in list or for 
                          # all colectiions like set, tuple etc
                          
print("---------------------------------------------")

fruits[0] = "pineapple"
 
for fruit in fruits:
    print(fruit)
    
print("------------------------------------------")

fruits.append("Mango")      # adds at the end of lsit
print(fruits)

print("-------------------------------------")

fruits.remove("pineapple")  # removes the desired value from list
print(fruits)

print("------------------------------------")

fruits.insert(0, "Dragon fruit")  # inserts desired value at desired index without
                                  # removing that value in index
print(fruits)


print("--------------------------------")

fruits.sort()                      # sorts list in alphabaic order
print(fruits)

print("--------------------------------")

fruits.reverse()                   #reverse the list
print(fruits)

print("--------------------------------")

print(fruits.index("Mango"))       # returns index of the desired element the list

print("--------------------------------")

print(fruits.count("banana"))    #counts how many time banana is in list
                                 # as duplicates are allowed

print("--------------------------------")

fruits.clear()                     # clears the list
print(fruits) 


# use this to check all possible methods and attributes you can apply to a list

# print(dir(fruits))    

# use this to check all possible methods and attributes DESCRIPTION 
# you can apply to a list

# print(help(fruits))    