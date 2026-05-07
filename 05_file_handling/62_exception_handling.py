
# Exception = An event tha interrupts the flow of program
#             (ZeroDivisionError, TypeError, ValueError)
#             1. try, 2. except, 3. finally

try:
    number = int(input("Enter a number: "))
    print(1 / number)
except ZeroDivisionError:
    print("You can divide by zero IDIOT!!")
except ValueError:
    print("Enter only numbers please!")   
except Exception:                                   # can also be used but its to broad of a clause 
                                                    # where we dont know what went 
    print("something went wrong")                   # wrong in program it shows something 
                                                    # like "something went wrong"
                                                    # so its considered a bad practice
                                                    # but if you have covered all posible errors
                                                    # than it can be used
finally:
    print("Do sum clean-up here")                   # finally block always executes
                                                    # so most of the time its for clean up 
                                                    # like if we worked on a file in above code
                                                    # and we opened the file than finally block will
                                                    # close it before program closes so it doesnt 
                                                    # keep running in the background even 
                                                    # if program has ended              