# for loop = executes a block of code a fixed number of times.
#            you can iterate over a range, string, sequence, etc


for x in range(1, 11):
    print(x)
    
print("____________________________________________________")

for x in reversed(range(1, 11)):   # reverses the range instead of 1 to 10 
    print(x)                       # it will print 10 to 1
print("HAPPY NEW YEAR!!")

print("____________________________________________________")

for x in range(1, 11, 3):         # step counter which skips the value
    print(x)                      # but here -1 doesnt reverse the value
                                  # unlike string indexing which is 
                                  # applied on a sequence
                                  # value can be reversed if we change 1 with 11 
                                  # and 11 with 1 than change step counter to -1

print("____________________________________________________")

credit_card = "1234-5678-9012-3456"
for x in credit_card:
    print(x)
    
print("____________________________________________________")

for x in range(1, 21):
    if x==13:      
       continue    #skips 13
    else:
        print(x)
    

