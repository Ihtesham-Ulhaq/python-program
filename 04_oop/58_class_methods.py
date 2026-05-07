
# Class methods = Allow operation related to the class itself
#                 Take (cls)) as the first parameter, which represents the class itself.
# (cls) represents class itself
# (self) represents the object created from that class

class Student:
    
    count = 0
    Total_gpa = 0
    
    def __init__(self,name ,gpa):
        self.name = name
        self.gpa = gpa
        Student.count += 1
        Student.Total_gpa += gpa
    # INSTANCE METHOD  
    def get_info(self):
        return f"{self.name} {self.gpa}"
    
    @classmethod
    def get_count(cls):
        return  f"Total # of students: {cls.count}"
    
    @classmethod
    def get_average_gpa(cls):
        if cls.count == 0:
            return 0
        else:
            return f"Average gpa: {cls.Total_gpa / cls.count:.2f}"
    
student1 = Student("Spongbob", 3.2)    
student2 = Student("Patrick", 2.0)    
student3 = Student("Sandy", 4.0)    

print(Student.get_count())
print(Student.get_average_gpa())