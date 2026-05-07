
# .json file have key: value pairs 
# so it made up of dictinary

import json

employee = {
    "name": "Spongebob",
    "age" : 30,
    "job" : "Cook"
}


file_path = "C:/Users/moew/Desktop/output.json"

# cant write a list or any colection of data directly in file using write() function
try:
    with open(file= file_path, mode= "x") as file:
        json.dump(employee, file , indent= 4)   # indent= was only used to make the file more readable 
                                                #it will give 4 spaces from the margin of the file 
                                                # start and start new line after every key value pair
        print(f"Json file '{file_path}' was created")
except FileExistsError:
    print("That file alredy exists! ")