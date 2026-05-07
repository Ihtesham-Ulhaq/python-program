
# Python writing files (.txt, .json, csv)

text_data = "I like Sushi!"

file_path = "output.txt"

# here 'w' is for write                                           
#  'x' also writes if file_path doesnt exists but if it exists 
#  then it will show an error
# 'a' to append a file
# 'r' to read a file

# used file= and mode= for easier reading but they are not needed 
# it like just keyword variable for easy reading

""" with open(file= file_path, mode= "w") as file:
    file.write(text_data)
    print(f"txt file '{file_path}' was created") """


try:
    with open(file= file_path, mode= "x") as file:
        file.write(text_data)
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("That file alredy exists! ")
    
# 'a' append will add data in existing file without creating a new one
try:
    with open(file= file_path, mode= "a") as file:
        file.write("\n" + text_data)
        print(f"Text was added in '{file_path}' ")
except FileExistsError:
    print("That file alredy exists! ")
    
               