temp = 20
is_raining = True
#the if statement is executed if even 1 statement is true
if temp > 35 or temp < 0 or is_raining:
    print("The outdoor event is cancelled")
else:
    print("The outdoor event is still scheduled")
print("-----------------------------------------------------------------")

temp1 = 20
is_sunny = True
#all statement needs to be true to execute if statement
if temp1 >= 28 and is_sunny:
    print("It is HOT outside 🥵")
    print("It is sunny ☀️")
elif temp1 <= 0 and is_sunny:
    print("It is COLD outside 🥶")
    print("It is sunny ☀️")
elif 28 > temp1 > 0 and is_sunny:
    print("It is WARM outside 😊")
    print("It is sunny ☀️")
# not (not true,not false) if is_sunny is false not makes it true
elif temp1 >= 28 and not is_sunny:
    print("It is HOT outside 🥵")
    print("It is Cloudy 🌥️")
elif temp1 <= 0 and not is_sunny:
    print("It is COLD outside 🥶")
    print("It is Cloudy 🌥️")
elif 28 > temp1 > 0 and  not is_sunny:
    print("It is WARM outside 😊")
    print("It is Cloudy 🌥️")
    
    