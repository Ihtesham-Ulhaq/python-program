
# class variable = Shared among all instances of a class
#                  Defined outside of constructor
#                  Allow you to share data among all object created from that class

class Student:
    
    class_year = 2024                  # class variable
    num_students = 0
    def __init__(self, name, age):
        self.name = name
        self.age = age                 # instance variable
        Student.num_students += 1      # didnt use self bcz if we use it it will reset 
                                       # to 0 for every new object we make 
                                       # with self its like 
                                       # student1.num_student which will increament 1 
                                       # only when student1 is called 
                                       # but with student.num_students it will always 
                                       # increament whenever we make a object
# object    
student1 = Student("Dio", 30)
student2 = Student("Jack", 25)
student3 = Student("Squidward", 55)
student4 = Student("Sandy", 27)


print()
print()

print(student1.name)
print(student1.age)
print(Student.class_year)                 # OR print(student1.class_year
#only helps is readability as we can know by one look its a class variable

print()
print("********************")
print()

print(student2.name)
print(student2.age)
print(Student.class_year)


print()
print("**********************")
print()

print(f"My graduating class of year {Student.class_year} has {Student.num_students}")
print(student1.name)
print(student2.name)
print(student3.name)
print(student4.name)
