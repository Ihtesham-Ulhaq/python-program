# Duck typing = Another way to achieve polymorphism beside Inheritance
#               Object must have the minimum necessery attributes/methods
#               "If it looks like a duck and quacks like a duck,it must be a duck."

class Animal:
    alive = True
    
class Dog(Animal):
    def speak(self):
        print("WOOF!!")

class Cat(Animal):
    def speak(self):
        print("MEOW!!")
        
class Car:
    
    alive = False
    
    def speak(self):                 #  minimum necessery attributes/methods
        print("HONK!!")              #  "If it looks like a duck and quacks like a 
                                     #   duck,it must be a duck."
        

animals = [Dog(), Cat(), Car()]     # car isnt a animal but it has all necessery attributs/methods
                                    # of animal to be considerd one

for animal in animals:
    animal.speak()
    print(animal.alive)