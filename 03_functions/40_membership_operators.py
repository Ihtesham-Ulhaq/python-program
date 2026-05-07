# Membership operators = used to test whether a value or variabele is found in a sequence
#                        (string, list, tuple, set, or dictionary)
#                         1. in
#                         2. not in

word = "APPLE"                                 #string

letter = input("Guess a letter in secert word: ")

if letter in word:
    print(f"There is a {letter}")
else:
    print(f"{letter} was not found")
    
    
print()
print()

if letter not in word:
    print(f"{letter} was not found")
else:
    print(f"There is a {letter}")
    
    
print()
print()

students = {"Jordon", "Gon", "dio", "Jackson"}               #set and tuple behave same 
                                                    
student = input("Enter the name of the student: ")

if student in students:
    print(f"{student} is a student")
else:
    print(f"{student} was not found")
    
print()
print()

if student not in students:
    print(f"{student} was not found")
else:
    print(f"{student} is a student")
    
print()

grades = {"Jordon": "A",       # dictionary
            "Gon": "B",
            "dio": "C",
            "Jackson": "D"} 

student = input("Enter the name of the student: ")

if student in grades:
    print(f"{student} grade is {grades[student]}")
else:
    print(f"{student} was not found")
    
print()
print()

email = "ABC@gmail.com"

if "@" and "." in email:
    print("Valid Email")
else:
    print("Invalid email")