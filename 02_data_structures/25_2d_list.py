
# tuple () and sets {} also have the same method to make a 2D tuple or set
# you can also create a list with tuple elements or tuple with list elements 
# same goes for set and vise versa

#          [(),      //list with tupple
#           ()]
#          
#          ([],
#           [])      //tupple with list
#         
#          [{},
#           {}]     //list with sets 
#
#    etc.       
#
#    be mindful of whose you make this as we have read before 
#    some can be changed with fixed index while other cant 
#    and are disorganised so changes cant be made later in program
#
# 1D lists     # place them like a grid 

              # downward elements are columns
fruits =     ["apple", "orange", "banana", "coconut"]    # 0 index in 2D list
vegetables = ["aloo", "dahnya", "payaz", "phindi"]       # 1 index in 2D list
meats =      ["chicken", "fish", "mutton", "beef"]       # 2 index in 2D list
             # each list is a row
# 2D list

rashan = [fruits, vegetables, meats]

print(rashan)  #prints whole 2D list in single line

print("---------------------------------------------------")

# prints every 1D list on different line
for collection in rashan:
    print(collection)  

print("-------------------------------------------------")

print(rashan[1])

print("------------------------------------------------------------")

print(rashan[0][2])                                 # [2] is the index of element in 1D list
                                                    # just like 2D array in c++
                                                    # list[row][columns]
      
print("-----------------------------------------------------")

                                                
rashan = [["apple", "orange", "banana", "coconut"],   # works same as above
          ["aloo", "dahnya", "payaz", "phindi"],       
          ["chicken", "fish", "mutton", "beef"]]                           

for collection in rashan:       # same as above
    print(collection)   
print("------------------------------------------")
   
# to print every element of single list we use nested loop

for collection in rashan:  
    for food in collection:     
        print(food, end=" ")      # without end and print() every element will be on new line 
    print()                       # but this way we seperate elements with a space and  
                                  # list with a new line

