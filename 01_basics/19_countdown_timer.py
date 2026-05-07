import time

my_time = int(input("Enter the time in second: "))

for x in range(my_time, 0, -1):         # counts backwords or use reverse function
    seconds = x % 60                    # 65 % 60 gives 5 as a reminder which are 
                                        # 5 second
                                        
    minutes = int(x / 60) % 60          # 65/60 gives 1 and than 1 % 60 turn 
                                        # which gives 1 as reminder so 1 minute
                                        
    hours = int(x/3600)                 # 1 hour = 3600sec
                                        # so 7234/3600 is 2 hours and the reminder
                                        # is ignored which is 34
                                        # we can also add days if we do modulus 
                                        # of 24 in hours formula too
                                        #
                                        #like int(x/3600)%24
                                        #
    print(f"{hours:02}:{minutes:02}:{seconds:02}")      
    time.sleep(1)                       # delays output by number of second in ( )
    
print("TIME'S UP!!")