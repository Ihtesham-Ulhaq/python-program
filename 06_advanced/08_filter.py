# filter() = creates a collection of elements from an iterable for which a function returns true

# filter(function, iterable)

friends = [("Rolf", 16),
           ("Adam", 22),
           ("Anne", 20),
           ("Mary", 17),
           ("John", 16),
           ("Bob", 18),
           ("Charlie", 23)]

age = lambda data: data[1] >= 18

friends_over_18 = list(filter(age, friends))

for i in friends_over_18:
    print(i)
