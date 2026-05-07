
# .csv = comma seperated values
#        common for spreadsheet of data where commas are used to seperate data


import csv

employees = [["Name", "Age", "Job"],
            ["Spongebob", 30, "Cook"],
            ["Patrick", 37, "Unemployed"],
            ["Sandy", 27, "Scientist"]]


file_path = "C:/Users/moew/Desktop/output.csv"

# cant write a list or any colection of data directly in file using write() function
try:
    with open(file= file_path, mode= "x", newline= "") as file:
        writer = csv.writer(file)
        for row in employees:
            writer.writerow(row)
            
        print(f"csv file '{file_path}' was created")
except FileExistsError:
    print("That file alredy exists! ")