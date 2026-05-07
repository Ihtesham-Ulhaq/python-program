
# Decorator = A function that extends the behaviour of another function
#             without modifying the base function
#             Pass the base function as an arguments to the decorator

#             @add_sprinkles
#             get_ice_cream("vanilla")

# Basic syntax to create a decorator
'def add_sprinkles(func):'
'    def wrapper():'
'        func()'
'    return wrapper'

def add_sprinkles(func):
    def wrapper(*args, **kwargs):           # without wrapper function this code will execute just from 
        print("*You add sprinkles 🎊*")    # writting @add_sprinkles decorator.but we only want to execute 
        func(*args, **kwargs)               # it when we call a function with decorator on top
    return wrapper

def add_fudge(func):
    def wrapper(*args, **kwargs):           # *args, **kwargs where added bcz our base function has 
        print("*You add fudge 🍫*")         # a argument(variable) which need to be also processed
        func(*args, **kwargs)               # in the wrapper function so we added these so that 
    return wrapper                          # it can accept as many aruguments or keyword arguments
                                            

@add_sprinkles
@add_fudge
def get_ice_cream(flavor):
    print(f"Here is your {flavor} ice cream🍧")
    
    
get_ice_cream('Vanilla')

get_ice_cream("chocolate")