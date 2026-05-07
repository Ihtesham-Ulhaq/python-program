
# static methods = A method that belong to a class rather than an object from that class(instance)
#                  Usually used for general utility functions

# Instance methods = Best for operations on instances of the class (objects)
# static methods = Best for utility functions that do not need access to class data


class Employee:
    
    def __init__(self, name, position):
        self.name = name
        self.position = position
    # Instance method   
    def get_info(self):
        return f"{self.name} = {self.position}"
    
    # no object needed to run this function as it is static
    # and doesnt need any info from employee class to run it.
    
    @staticmethod   # decorator
    def is_valid_position(position):  # No self needed here as it can run without an object directly 
                                      # using class
        valid_position = ["Manager", "Casher", "Cook", "Janitor"]
        return position in valid_position
    
""" employee1 = Employee("ihte", "Manager") #To use a instance function we have to create an object first
print(employee1.get_info()) """
# 1. # whereas static function can do it with both 
""" employee = Employee.is_valid_position("Manager")
print(employee) """
# 2. 

""" print(Employee.is_valid_position("Cook"))

print(Employee.is_valid_position("Scientist")) """

employee1 = Employee("Eugune", "Manager")
employee2 = Employee("Squidward", "Cashier")
employee3 = Employee("Spongebob", "Cook")


print(Employee.is_valid_position("Rocket Scientist"))
print(employee1.get_info())
print(employee2.get_info())
print(employee3.get_info())
