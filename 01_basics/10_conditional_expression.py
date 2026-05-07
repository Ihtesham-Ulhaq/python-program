# conditional expression = A one-line shortcut for the if-else statement(ternary operator)
#                          print or assign on of two values based on condition
#
#                   syntax:
#                          X if condition else Y

num = 5

print("Positive" if num > 0 else "Negative")
print("________________________________________________________")

result = "EVEN" if num % 2 == 0 else "ODD"
print(result) 
print("_________________________________________________________")

a = 5
b = 7

max_num = a if a > b else b
min_num = a if a < b else b

print(max_num)
print(min_num)
