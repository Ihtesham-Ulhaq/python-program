# List comprehenshion = A concise way to create lists in python
#                       compact and easier to read then traditional loop
#                       [expression for value in iterable if condition]

doubles = []                  

#normal for loop 

for x in range(1, 11):
    doubles.append(x * 2)

print(doubles)

print()
print()
print()

#list comprehension
#[expression for value in iterable] was used in list as we dont have any if condition
multiple_of_2 = [x * 2 for x in range(1 , 11)] 

print(multiple_of_2)

multiple_of_3 = [y * 3 for y in range(1 , 11)] 

print(multiple_of_3)

squres = [pow(z, 2) for z in range(1 , 11)] 

print(squres)


print()
print()
print()

fruits = ["apple", "orange", "banana", "coconut"]
#making fruits uppercase
fruits = [fruit.upper() for fruit in fruits]
print(fruits)

#OR

fRUITS = [fRUIT.upper() for fRUIT in ["apple", "orange", "banana", "coconut"]]
print(fRUITS)

#to print first letter of every element

fruits = ["apple", "orange", "banana", "coconut"]
#making fruits uppercase
fruits_chars = [fruit[0] for fruit in fruits]  #fruits[0] return first letter of every elements
print(fruits_chars)

print()
print()


numbers = [1, -2, 3, -4, 5, -6, 8, -7]
positive_nums = [num for num in numbers if num >= 0]
negative_nums = [num for num in numbers if num < 0]
even_num =[num for num in numbers if num % 2 == 0]
odd_num =[num for num in numbers if num % 2 == 1]

print(positive_nums)
print(negative_nums)
print(even_num)
print(odd_num)

# grading list

grades = [85, 42, 79, 90, 56, 61, 30]
passing_grades = [grade for grade in grades if grade >= 60]

print(passing_grades)