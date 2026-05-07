



employees = ["Eugene", "Squidward", "Spongebob", "Patrick"]


file_path = "C:/Users/moew/Desktop/output.txt"

# cant write a list or any colection of data directly in file using write() function
try:
    with open(file= file_path, mode= "x") as file:
        for employee in employees:
            file.write(employee + "\n")
        print(f"txt file '{file_path}' was created")
except FileExistsError:
    print("That file alredy exists! ")