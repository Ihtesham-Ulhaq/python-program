# map() = applies a function to each item in an iterable (list, tuple, etc.)
#
# map(function, iterable)

store = [
    ("shirt", 3000.00),
    ("pants", 2500.00),
    ("jacket", 5000.00),
    ("socks", 100.00)
]

to_pkr = lambda data: (data[0], data[1] * 300)
to_dollars = lambda data: (data[0], float(f"{data[1] / 300:.2f}"))

store_pkr = list(map(to_pkr, store))
store_dollars = list(map(to_dollars, store))
for item in store_pkr:
    print(item)
print("///////////////////")
for item in store_dollars:
    print(item)
