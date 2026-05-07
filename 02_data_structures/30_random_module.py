import random


# print(help(random))               // explain all modules in random header 

low = 1
high = 100 

number = random.randint(low, high)   # provides random integer value in range
print(number)

print("----------------------")

numfloat = random.random() # provides a random floating number from 0 to 1
print(numfloat)

print("----------------------")

options= ("Rock", "Paper", "Scissors")
option = random.choice(options)       # choose random value from a required list, tuple, set or dictionary etc
print(options)

print("----------------------")

cards = ["2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K", "A"]
random.shuffle(cards)                #shuffles the card list at random
print(cards)