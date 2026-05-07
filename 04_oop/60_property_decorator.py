
# @property = Decorator used to define method as property (it can be accessed like an atribute)
#             Benefits: Add aditional logic when read, write, or delete attributes 
#             Gives you getter, setter and delter methods

class Rectangle:
    def __init__(self, width, height):
        self._width = width     # _ before a variable in a class means its a 
        self._height = height   # protected variable or is set to private
    
    @property   
    def width(self):
        return f"{self._width:.1f}cm"
    
    @property
    def height(self):
        return f"{self._height:.1f}cm"
    
    @width.setter
    def width(self, new_width):
        if new_width > 0:
            self._width = new_width
        else:
            print("Width must be greater than 0 ")   
                   
    @height.setter
    def height(self, new_height):
        if new_height > 0:
            self._height = new_height
        else:
            print("Height must be greater than 0 ") 
            
    @width.deleter
    def width(self):
        del self._width
        print("Width has been deleted")  
    
    @width.deleter
    def height(self):
        del self._height
        print("Height has been deleted")  
        
        
rectangle = Rectangle(3, 4)
print(rectangle._width)      
print(rectangle._height)
print("********************")
rectangle.width(0)
rectangle.width(5)
print("********************")
rectangle.height(-1)
rectangle.width(9)
print("********************")

print(rectangle.width)      # these can be done even without property decorator and we can also access
print(rectangle.height)     # private variable of a class like this but thats a bad practice
                            # so we make @property decorators for private variables or variables 
                            # for which we need a specefic type of output. and access them 
                            # through @property methods
                            
del rectangle.width
del rectangle.height