# while loop = execute some code WHILE some condition remains true

name = input("Enter your name: ")

while name =="":
    print("You didn't enter your name.")
    name = input("Enter your name: ")

print(f"Hello {name}")
    
print("_____________________________________")  
    
age = int(input("Enter your age: "))

while age < 0:
    print("Age cant be negative")
    age = input("Enter your age: ")

print(f"You are {age} year/s old")

print("___________________________________")

food = input("Enter a food you like (q to quit):")

while not food == "q":
    print(f"You like {food}")
    food = input("Enter a another food you like (q to quit):")

print("bye")


print("__________________________________")

num = int(input("Enter a number from 1 to 10: "))

while num < 1 or num > 10:
    print(f"{num} is not valid.")
    num = int(input("Enter a number from 1 to 10: "))
    
print(f"Your nmber is {num}")

    