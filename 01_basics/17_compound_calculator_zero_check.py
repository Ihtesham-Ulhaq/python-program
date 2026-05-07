principle = 0
rate = 0
time = 0

# while loop is always true but when we enter value and if statement is executed 
# when value is less then 0 or else statement is executed 
while True:
    principle = float(input("Enter the principle ammount: "))
    if principle < 0:
        print("Principle cant be less than zero")
    else:
        break


while True:
    rate = float(input("Enter the interest rate: "))
    if rate < 0:
        print("Interest rate cant be less than zero")
    else:
        break
        
        
while True:
    time = int(input("Enter the time in years: "))
    if time < 0:
        print("Time cant be less than zero")
    else:
        break
        
total = principle * pow((1 + rate/100),time)

print(f"Balance after {time} year/s: ${total:.2f}")