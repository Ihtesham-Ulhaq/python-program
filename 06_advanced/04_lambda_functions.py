# lambda functions are small anonymous functions defined with the lambda keyword.
# They can take any number of arguments but can only have one expression.
# The expression is evaluated and returned.
# useful for short, throwaway functions.

# Syntax: lambda arguments: expression


double = lambda x: x * 2
print(f"Double:{double(5)}")

multiply = lambda x, y: x * y
print(f"Multiply:{multiply(3, 4)}")

add = lambda x, y, z: x + y + z
print(f"Add:{add(1, 2, 3)}")

full_name = lambda first_name, last_name: first_name + " " + last_name
print(f"Full Name:{full_name('John', 'Doe')}")

age_check = lambda age : "Adult" if age >= 18 else "Minor"
print(f"Age Check:{age_check(19)}")
