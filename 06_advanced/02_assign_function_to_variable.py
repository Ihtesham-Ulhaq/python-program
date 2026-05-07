
# Assigning Functions to Variables
# In Python, functions are first-class citizens, meaning they can be assigned to variables,
# passed as arguments to other functions, and returned from other functions.
# every function is object without ()
# so we can assign it to a variable and use that variable to call the function.
# because without () we are not calling the function, we are just referring to its address in memory.
say = print
say("I cant believe it works! :O")


def hello():
    say("Hello!")


greet = hello
greet()
