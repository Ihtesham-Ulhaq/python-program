
num_pad = ((1, 2, 3),                  # we used tupple bcz its organised and faster than list 
           (4, 5, 6),                  # and cant be changed as we dont have to add any element later 
           (7, 8, 9),                  # in program.
           ("*", 0, "#"))              # list is same but slower then a tupple and can be changed later 
                                       # in program. also both allows duplicate
for row in num_pad:                    # set disorganised so output is random 
    for num in row:                    # and doesnt allow duplicates
        print(num, end=" ")
    print()