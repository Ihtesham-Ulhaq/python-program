
class Car:
    def __init__(self, model, year, color, for_sale):            
        self.model = model                                      
        self.year = year                                         
        self.color = color             
        self.for_sale = for_sale 
        
    # methods or function same as c++
    
    def drive(self):
        print(f"You are driving a {self.color} {self.model}")
        
    def stop(self):
        print(f"You are stopping a {self.color} {self.model}")
        
    def describe(self):
        print(f"{self.year} {self.color} {self.model}")
        