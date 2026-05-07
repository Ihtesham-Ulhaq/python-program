# if __name__ == __main__: (this script can be imported OR run standalone)
#                          Functions and classes in this module can be reused   
#                          without the main block of code executing


# Good practice(code is modular,
#               helps readability,
#               leaves no global variable,
#                avoid unintented execution)

# example . Library = Import library for functionality
#                     when running library directly,display a help page

# ALT + SHIFT + A for multi line comments 

# 1. both 1. need to be a executable code at same time and same for other
# execute this script 

""" from script2 import *               #import * means everything

print(__name__)  """   

# 2.

""" print(__name__)    """   

# 3.

""" def favourite_fruit(food):   # user-defined function
    print(f"your favourite fruit is {food}")
    
def main():                 # main function user defined
    print("This is script1")
    favourite_fruit("pizza")
    print("goodbye!")
    
    
if __name__ == "__main__":     # as we know when we run script1 the __name__
    main()                     # is equal to __main__ wherease when we import it
                               # in other program its in script1 so this 
                               # if will onky run when we exclusively run 
                               # script1 or either we have to call main()
                               # to run the code which cant be executed 
                               # if we import it
# everything which we want to only display when we run the script1 itself should be in 
# statement  """

# 4. 

""" def favourite_fruit(food):   
    print(f"your favourite fruit is {food}")
                    
print("This is script1")
favourite_fruit("pizza")
print("goodbye!")
 """
# 5.

""" def favourite_fruit(food):  
    print(f"your favourite fruit is {food}")
    
def main():                
    print("This is script1")
    favourite_fruit("pizza")
    print("goodbye!")
    
    
if __name__ == "__main__":     
    main() """ 
    
# 6. 

def favourite_fruit(food):  
    print(f"your favourite fruit is {food}")
    
def main():                
    print("This is script1")
    favourite_fruit("pizza")
    print("goodbye!")
    
    
if __name__ == "__main__":     
    main() 
 