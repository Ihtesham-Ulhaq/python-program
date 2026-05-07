
# Object = A "Bundle" of related attributes (variable) and methods (function)
#          EX. phone, cup , book
#          you need a class to create many objects

# class = (blueprint) used to design the structure and layout of an object 

# objects can be written here but they take to much space so we can 
# make a object script of it and import it from there whenever we need it

""" class Car:
    def __init__(self, model, year, color, for_sale):            # works as constructor    
        self.model = model                                       # dunder = double underscore
        self.year = year                                         # so we read __init__ as dunder init
        self.color = color
        self.for_sale = for_sale   """                        
#  to import a python file or script from a folder
#  from file_name.script_name(which contains the object) import Object
# if it wasnt in file it would be as 
# from car import Car
from objects.car import Car

car1 = Car("Mustang", 2024, "Red", False)
car2 = Car("Coverette", 2025, "Blue", True)
car3 = Car("Charger", 2026, "Yellow", True)

print(car1)              # gives memory address

print(car1.model)        # gives model same as c++ access attributes with (.)
print(car1.year)
print(car1.color)
print(car1.for_sale)
car1.drive() 
car1.stop()
car1.describe()

print("*********************")



print(car2.model)        
print(car2.year)
print(car2.color)
print(car2.for_sale)
car2.drive()
car2.stop()
car2.describe()

print("*********************")


print(car3.model)        
print(car3.year)
print(car3.color)
print(car3.for_sale)
car3.drive()
car3.stop()
car3.describe()
