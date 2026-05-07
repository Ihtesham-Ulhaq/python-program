
import csv

file_path = "C:/Users/moew/Desktop/output.csv"

try:
    with open(file_path, "r") as file:
        content = csv.reader(file)
        for line in content:
            print(line)
           
except FileNotFoundError:
    print("That was file was not found")
except PermissionError:  # you can demostrate it by creating a text file
                         # using writing text file example.
                         # and then going to that files properties
                         # and then go to security than deny every access to system
                         # and administration
    print("You do not have permission to read that file")