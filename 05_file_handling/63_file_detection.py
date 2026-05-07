
# Python file detection

# for file detection we can use a relative or absolute

# Relative = folder/text.txt
# absolute = C:/Users/Bro/Desktop/text.txt

import os


file_path = "filefordetection.txt"

if os.path.exists(file_path): 
    print(f"The location '{file_path}' exites")
    if os.path.isfile(file_path):
        print("That is a file")
    if os.path.isdir(file_path):
        print("That is a directory")        # directory is a folder and they dont have a extension
else:
    print("That location doesnt exites")
