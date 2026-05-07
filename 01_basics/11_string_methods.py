
name = input("Enter your full name: ")

phone_number = input("Enter your phone number #: ")

# give the length of string
result =len(name)
print(result)
print("__________________________________________________")

# find() gives the index of the thing u wrote in () from the name which 
# it is attached to well in this example its a black space
result = name.find(" ")
print(result)

print("__________________________________________________")

# rfind() gives the index of the thing u wrote in () from the name which 
# it is attached to well in this example its a black space but in 
# reverse it starts from last index unlike find() which starts 
# from 0 index.

# if python cant find any thing it returns -1 as the index starts from 0
result = name.rfind(" ")
print(result)

print("________________________________________________")

# capitalize retuns a string with first uppercase  letter
name= name.capitalize()
print(name)

print("_______________________________________________")

# upper() makes all letter uppercase
name = name.upper()
print(name)

print("______________________________________________")

# lower() makes all letter lowercase
name = name.lower()
print(name)

print("______________________________________________")

# isdigit return true if variable contains only digits or else false
result = name.isdigit()
print(result)

print("______________________________________________")

# isalpha return true if variable contains only alphabets or else false 
# even if it contains spaces
result = name.isalpha()
print(result)

print("______________________________________________")

# count() return total amount a charater appears in the string
result = phone_number.count("-")
print(result)

print("______________________________________________")

# replace() changes the first argument with second argument. 
# In this example (-) dashes are replaced with empty string("")
result = phone_number.replace("-", "")
print(result)

print("______________________________________________")

# type help(str) to get all the string method u can apply on string

print(help(str))
