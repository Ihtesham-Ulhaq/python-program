# *args    = allows you to pass multiple non-key arguments
# **kwargs = allows you to pass multiple keyword-aruguments
#            *  unpacking operator
#            1. positional 2. default 3. keyword 4. ARBITRARY

# *args create a tuple [ ] of the data user enters
# **kwargs create a dictionary {key:values} of the data user enters 

def add(*nums):
    total = 0
    for num in nums:
        total += num
    return total

print(add(1, 3, 6, 8, 0, 9, 10)) 

print("//////////////////////////////////////")

def display_name(*args):
    for arg in args:
        print(arg, end=" ")
        
display_name("Dr.", "Satoshi", "Itsuka")
print()
print("///////////////////////////////////")

def print_address(**kwargs):                  # type print(type(kwargs)) to check its type 
    for value in kwargs.values():             # but its a dictionary.
        print(value)
    print()
    for key in kwargs.keys():
        print(key)
    print()
    for key, value in kwargs.items():
        print(f"{key}: {value}")
            
        
print_address(house="27",
              street="Street III",              # just for for readablity but they can 
              city="Faisalabad",                # be written on same line
              province="Punjab",
              zip="38000")


print()
print()
print()
print("////////////////EXERCISE////////////////")

def shipping_lable(*args, **kwargs):
    for arg in args:
        print(arg, end=" ")
    print()
    if "house" in kwargs:
        print(f"{kwargs.get('street')} {kwargs.get('house')}")
    elif "pobox" in kwargs:
        print(f"{kwargs.get('street')}")
        print(f"{kwargs.get('pobox')}")
    else:
        print(f"{kwargs.get('street')}")
        
    print(f"{kwargs.get('city')} {kwargs.get('province')}, {kwargs.get('zip')}")
    


shipping_lable("Dr.", "Micheal", "Jordon", "II",                # non key argments or *args
                house="#27",
                street="Street III",              
                city="Faisalabad",                              # keyword arguments or **kwargs
                province="Punjab",                              # **kwargs should be always be 
                zip="38000")                                    # after *args

shipping_lable("Dr.", "Micheal", "Jordon", "II",             
                pobox="PO box #7888",
                street="Street III",              
                city="Faisalabad",                             
                province="Punjab",                            
                zip="38000")                                    