# list comprehension = a more concise way to create lists
#                      consist of brackets containing an expression
#                      can replace for loops and certain lambda functions
#                      list[expression for item in iterable]
#                      list[expression for item in iterable if conditional]
#                      list[expression if/else for item in iterable]

squares = []
for i in range(1, 11):
    squares.append(i * i)
print(squares)


squares = [i * i for i in range(1, 11)]
print(squares)

students = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0]
passed_students = [student for student in students if student >= 60]
print(passed_students)

students = [100, 90, 80, 70, 60, 50, 40, 30, 20, 10, 0]
passed_student = list(filter(lambda data: data >= 60, students))
print(passed_student)


passed_students = [student if student >= 60 else "failed" for student in students]
print(passed_students)