# module = a file containing code you want to include in your program
#          use 'import' to include a module(built-in or your own)
#          useful to break up a large program reuseable seperate files

# to get all modules name
""" print(help("modules"))  """ 
# to get all discription of math module which include vatiable or function       
""" print(help("math"))  """              

#import math  

#or

#import math as m
#print(m.pi)

#or

""" from math import pi   

print(pi) """   #can be confusing if import and variable name is same 


from math import e

a, b, c, d = 1, 2, 3, 4

print(e ** a)
print(e ** b)
print(e ** c)
print(e ** d)

print()
print()

a, b, c, d, e = 1, 2, 3, 4, 5

print(e ** a)
print(e ** b)
print(e ** c)
print(e ** d)
print(e ** e)

print()
print()
print()

# so it better to use 

import math

a, b, c, d, e = 1, 2, 3, 4, 5

print(math.e ** a)
print(math.e ** b)
print(math.e ** c)
print(math.e ** d)
print(math.e ** e)

print()
print()
print()

import examplemodule

result = examplemodule.pi
print(result)

result1 = examplemodule.square(3)
print(result1)

result1 = examplemodule.cube(3)
print(result1)

result1 = examplemodule.circumference(3)
print(result1)

result1 = examplemodule.area(3)
print(result1)

