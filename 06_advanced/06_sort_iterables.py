# sort() function = used with iterables

students = (
    ("John", "A", 15),
    ("Jane", "B", 12),
    ("Dave", "C", 10),
    ("Sara", "A", 14),
    ("Tom", "B", 11),
)

age = lambda ages: ages[2]
students_sorted = sorted(students, key=age, reverse=False)
for i in students_sorted:
    print(i)
