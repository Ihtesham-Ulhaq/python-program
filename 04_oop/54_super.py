# super() = Function used in a child class to call methods from a parent class (superclass).
#           Allows you to extend the functionality of the inherited method



class shape:
    def __init__(self,color, is_filled):
        self.color = color
        self.is_filled = is_filled
    
    def describe(self):
        print(f"It is {self.color} and {'filled' if self.is_filled else 'not filled'}")
        

class Circle(shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color, is_filled)
        self.radius = radius
        
    def describe(self): #circle(child) have same function as shape(parent) so when we call this function
                        #child's function will be used know as method overwriting
        print(f"It is a circle with an area if {3.14 * self.radius * self.radius}cm²")
        super().describe()  # used to extend the funtionality of describe function
                            # of child's function 

class Square(shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color, is_filled)
        self.width = width
        
    def describe(self): 
        print(f"It is a square with an area if {self.width * self.width}cm²")
        super().describe()  

class Triangle(shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color, is_filled)
        self.width = width
        self.height = height
        
    def describe(self): 
        print(f"It is a triangle with an area if {self.height * self.width / 2}cm²")
        super().describe()   

        
circle = Circle("Red", True, 5)
square = Square(color="Blue", is_filled=False, width=6)
triangle = Triangle(color="Yellow", is_filled=True, width=7, height=8)

print("**********CIRCLE**********")
print(circle.color)
print(circle.is_filled)
print(f"{circle.radius}cm")
circle.describe()
print("**********SQUARE**********")
print(square.color)
print(square.is_filled)
print(f"{square.width}cm")
square.describe()
print("**********TRIANGLE**********")
print(triangle.color)
print(triangle.is_filled)
print(f"{triangle.width}cm")
print(f"{triangle.height}cm")
triangle.describe()