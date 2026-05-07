# validate user input exercise
# 1. username is no more than 12 character
# 2. username must not contain spaces
# 3. username must not contain digits

username = input("Enter a username: ")

if len(username) > 12:
    print("Username can't be more than 12 character")
# find() will find spaces in username if there are any spaces it will return an 
# index but by using NOT the elif will only execute if there are spaces in username    
elif not username.find(" ") == -1:          
    print("Username can't contain spaces")  
elif not username.isalpha():
    print("Username can't contain numbers")
else:
    print(f"Welcome {username}")