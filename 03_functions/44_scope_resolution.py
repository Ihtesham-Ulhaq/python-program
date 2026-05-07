# Variable scope = where a variable is visible and accessible
# Scope resolution = (LEGB) Local -> Enclosed -> Global -> Built-in 
#                    (LEGB) is the sequence in which python compiler
#                    access it variable in a function or program

def func1():
    a = 1
    print(a)
# both function have a local variable which can only be accessed in there own function
def func2():
    b = 2
    print(b)
    
func1()
func2()

print("......................................................")

""" def func1():
    a = 1
    print(b)
# func1() cant print b while func2() cant print a as they are not in local 
def func2():
    b = 2
    print(a) """
    
def f1():                # This function will print f2() X value as it was in local  
    x = 1
    
    def f2():
        x = 2
        print(x)
    f2()
    
f1()


print(".......................................................")

def f1():                # This function will print f1() X value which is of ENCLOSED level
    x = 1                # as there is no local value 
    
    def f2():
        print(x)
        
    f2()
    
f1()

print("...............................................")

def func1():
    print(x)
    
def func2():
    print(x)
    
x = 3
# no x in functions we decleared X outside of function which is now a GLOBAL
# variable and both function can access it as there is no LOCAL or ENCLOSED
# variable
func1()
func2()


print()
print("...........................................")

from math import e

def fun1():
    print(e)    # Built-in variable 
    
fun1()

print("...................................")

def fun1():
    print(e)    # Built-in

e = 8           # global variable 
fun1()

# if we consider the (LEGB). function will print the GLOBAL variable 
# as it is before the BUILT-IN variable 