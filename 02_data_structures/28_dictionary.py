# Dictionary = a collection of {key:value} pairs
#              ordered and changeable. No duplicates

capitals = {"USA":"Washington D.C.",
            "Pakistan":"Islamabad",
            "India":"New Delhi",
            "China":"Beijing"} 

#   print(dir(capitals))  // to get all attributes and method for dictionary
#   
#   print(help(capitals)) // to get all attributes and method discription 

print(capitals.get("USA"))

print("-----------------------")

print(capitals.get("Japan"))

print("-----------------------")

if capitals.get("Japan"):
    print("That capital exists")
else:
    print("That capital doesn't exists")
    
print("-----------------------")
    
capitals.update({"Russia":"Mascow"})
capitals.update({"USA":"Detroit"})
print(capitals)

print("-----------------------")

keys = capitals.keys()            # to get only keys 
print(keys)
print()
for ky in capitals.keys():
    print(ky)

print("-----------------------")

values = capitals.values()        # to get only values
print(values)
print()
for val in capitals.values():
    print(val)

print("-----------------------")

items = capitals.items()
print(items)                       # resembles 2D list of tuples
print()
for key, value in capitals.items():  # gets both keys and values
    print(f"{key}: {value}")

print("-----------------------")

capitals.pop("China")      # to remove desired key value
print(capitals)

print("-----------------------")

capitals.popitem()   # removes latest key value in dictionary like stack in c++ last in first out
print(capitals)

print("-----------------------")

capitals.clear()
print(capitals)