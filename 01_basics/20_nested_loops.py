# nested loop = A loop within another loop (outer,inner)
#               outer loop:
#                   inner loop:


for x in range(3):
    for y in range(1, 10):
        print(y, end="")         # end="" will print x in same line 
                                 # instead of new line.we can add 
                                 # any string infront of end it will 
                                 # show in output 
    print()                      # this print will print a new line
                                 # and its with variable x loop      


print("----------------------------------")

rows = int(input("Enter number of rows: "))
columns = int(input("Enter number of columns: "))
symbol = input("Enter a symbol to use: ")

for x in range(rows):
    for y in range(columns):
        print(symbol, end="") 
    print() 