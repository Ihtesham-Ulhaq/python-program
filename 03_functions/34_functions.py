# function = A block of reusable code 
#            place () after the function to invoke it   

# select multiple code line and press ALT + SHIFT + A
# to make it a comment or undo the comment

#///////////////////////////////////////////////

""" def happy_birthday():
    print("Happy birthday!")
    print("You are old!")
    print("Happy birthday!")
    print()

happy_birthday()
happy_birthday()
happy_birthday() """

#/////////////////////////////////////////////////

""" def happy_birthday(name):
    print(f"Happy birthday to {name}!")
    print("You are old!")
    print("Happy birthday to you!")
    print()

happy_birthday("Bro")
happy_birthday("Steve")
happy_birthday("Mia") """

#//////////////////////////////////////////////////

def happy_birthday(name, age):
    print(f"Happy birthday to {name}!")
    print(f"You are {age} years old!!")
    print("Happy birthday to you!")
    print()

happy_birthday("Bro", 20)
happy_birthday("Steve", 45)
happy_birthday("Mia", 32)

#//////////////////////////////////////////////////

# return = statement used to end a function
#          and send a result back to caller

def add(x,y):
    z = x + y
    return z

def subtract(x,y):
    z = x - y
    return z

def multiply(x,y):
    z = x * y
    return z

def division(x,y):
    z = x / y
    return z

print(add(3, 7))
print(subtract(3, 7))
print(multiply(3, 7))
print(division(3, 7))

#////////////////////////////////////////////////////

def create_name(first, last):
    first = first.capitalize()
    last = last.capitalize()
    return first + " " + last

full_name = create_name("bro", "code")

print(full_name)

