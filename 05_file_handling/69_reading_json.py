import json

file_path = "C:/Users/moew/Desktop/output.json"

try:
    with open(file_path, "r") as file:
    
        content = json.load(file)
        print(content)
        print(content["name"])
except FileNotFoundError:
    print("That was file was not found")
except PermissionError:   # you can demostrate it by creating a text file 
                          #using writing text file example. py abd then going to that files properties 
                          # and then go to security than deny every access to system amd administration
    print("You do not have permission to read that file")