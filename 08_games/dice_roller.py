import random
# unicode character
# \u25CF                  //   ● ┌ ─ ┐ │ └ ┘
# \u250C
# \u2500
# \u2510
# \u2502
# \u2514
# \u2518
# print("\u25CF \u250C \u2500 \u2510 \u2502 \u2514 \u2518")

"┌───────────┐"
"│           │" 
"│           │"
"│           │"
"└───────────┘"

dice_art = {                               # dictionary {keys:value}
    1: ("┌───────────┐",
        "│           │",                   # here key is the number of dice
        "│     ●     │",                   # value is a tuple with dice shape
        "│           │",
        "└───────────┘"),
    2: ("┌───────────┐",
        "│  ●        │",
        "│           │",
        "│        ●  │",
        "└───────────┘"),
    3: ("┌───────────┐",
        "│  ●        │",
        "│     ●     │",
        "│        ●  │",
        "└───────────┘"),
    4: ("┌───────────┐",
        "│  ●     ●  │",
        "│           │",
        "│  ●     ●  │",
        "└───────────┘"),
    5: ("┌───────────┐",
        "│  ●     ●  │",
        "│     ●     │",
        "│  ●     ●  │",
        "└───────────┘"),
    6: ("┌───────────┐",
        "│  ●     ●  │",
        "│  ●     ●  │",
        "│  ●     ●  │",
        "└───────────┘")
}

dice = []
total = 0
num_of_dice = int(input("How many dice?: "))

for die in range(num_of_dice):
    dice.append(random.randint(1, 6))
# prints dice on seperate line
""" for die in range(num_of_dice):
    for line in dice_art.get(dice[die]):    
        print(line) """
# prints dice in single line
for line in range(5):
    for die in dice:
        print(dice_art.get(die)[line], end="")    # get(die) is row index
                                                  # while [line] is columns index and its
                                                  # in [ ] bcz its a tuple"""
    print()
    
for die in dice:
    total += die

print(f"total: {total}")