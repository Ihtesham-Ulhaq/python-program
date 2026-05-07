# indexing = accessing element of a sequence using [] (indexing operator)
#            [start : end : step]


#(start) index is inclusive
# (end) index is exclusive

  
# index concept is same as arrays in c++ where 0 is starting and so on 
# but when we write index in (end) it will be 1 index less or (end-1)
# thats why when we wrote print(credit_number[0:4]) where 4 index is a (-) dash
# it didnt comr is output thats why its exclusive


credit_number = "1234-5678-9012-3456"
#index start from 0
print(credit_number[0])
print(credit_number[0:4]) # or print(credit_number[:4])
print(credit_number[5:9])
print(credit_number[5:])
print(credit_number[-1])  # index with minus sign(-) starts the string from index
                          # where -1 will be last value of a string
                          # and -2 will be second last

#step will skip number of character according to the number written in step
print(credit_number[::2]) # skips every 1 character (step-1) from start to finish

#_______________exersice_________________

credit_number = "1234-5678-9012-3456"

last_digits = credit_number[-4:]
print(f"XXXX-XXXX-XXXX-{last_digits}")

# reversing string

# As we know (step-1) is what is printed so if it was simple 1 it will
# just print whole string without doing anything
# and like how we did above to start string from last we put minus(-) sign
# in index so when we have step = -1 and no start end limit it just starts the
# string from last index and prints whole string in reverse
credit_number = credit_number[::-1]
print(credit_number)