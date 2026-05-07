# Inheritance = Allows a class  to inherit attributes and methods from another class 
#               helps with code reuseability and extensibility
#               class Child(Parent)

class Animal:
    def __init__(self, name):
        self.name = name
        self.is_alive = True
        
    def eat(self):
        print(f"{self.name} is eating")
    
    def sleep(self):
        print(f"{self.name} is sleeping")
        
class Dog(Animal):
    def speak():
        print("WOOF!")

class Cat(Animal):
    def speak():
        print("MEOW!")

class Mouse(Animal):
    def speak():
        print("SQUEEK!")


dog = Dog("Scooby")

cat = Cat("Tom")

mouse = Mouse("Jerry")

print(dog.name)
print(dog.is_alive)
dog.eat()
dog.sleep()
dog.speak

print()
print("***************")
print()

print(mouse.name)
print(mouse.is_alive)
mouse.eat()
mouse.sleep()
mouse.speak
