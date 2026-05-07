# 1.

""" # when we import this script this print will always run even if dont want to as it is not 
# a dadicated function which needs to be called and to prevent things like 
# this we use if __name__ == "__main__" method

print(__name__)             #this will print __main__ if you execute this script
                            # bcz for this script the name of this script is main()
                            
                            # but if you import this script into another program or script like 
                            # we did in script1 this print will show script2 bcz that the name
                            # in which we imported this script in our script1  """

# 2.
# execute this script

""" import script1

print(__name__)  """

# 3.
# execute this script

""" from script1 import *   # nothing will happen as we didnt call the functions """

# 4. 
# execute this script

""" from script1 import *   # now other then function everything will execute from script1  """

# 5. 
# execute this script

from script1 import *

""" def favourite_drink(drink):
    print(f"Your favourite drink is {drink}")
    
print("This is script2")
favourite_fruit("sushi")
favourite_drink("coffee")
print("Goodbye!") """

# 6.
# execute this script

def favourite_drink(drink):
    print(f"Your favourite drink is {drink}")

def main():
    print("This is script2")
    favourite_fruit("sushi")
    favourite_drink("coffee")
    print("Goodbye!") 

if __name__ == "__main__":
    main()                      