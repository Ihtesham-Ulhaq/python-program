# walrus operator : used to assign values to variables as part of an expression
# This script demonstrates the use of the walrus operator (:=) in Python.

while True:
    if (user_input := input("Enter something (or 'exit' to quit): ")) == 'exit':
        print("Exiting the loop.")
        break

print(happy := True)


foods = list()
while (food := input("Enter a food item (or 'done' to finish): ")) != 'done':
    foods.append(food)

# without walrus operator
# foods = list()
# while True:
#     food = input("Enter a food item (or 'done' to finish): ")
#     if food == 'done':
#         break
#     foods.append(food)
