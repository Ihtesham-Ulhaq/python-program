# Match-case statement (Switch) : An alternative to using many 'elif' statement
#                                 Execute some code if the value matches 'case'
#                                 benefits: cleaner and syntax is more reaadable

def days_of_week(day):
    match day:
        case 1:
            return "It is Sunday"                  
        case 2:
            return "It is Monday"
        case 3:
            return "It is Tuesday"
        case 4:
            return "It is Wednesday"
        case 5:
            return "It is Thursday"
        case 6:
            return "It is Friday"
        case 7:
            return "It is Saturday"
        case _:                 # perform same as else bcz there is no default statement unlike c++
            return "not a valid day"

    
print(days_of_week(1))
    
def is_weekend(day):
    match day:
        case "Saturday" | "Sunday":    # | (or) operator 
            return True                
        case "Monday" | "Tuesday" | "Wednesday" | "Thurday" | "Friday":
            return False
        case _:                 
            return False

print(is_weekend("Monday"))