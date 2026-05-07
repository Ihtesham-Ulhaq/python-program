
from tkinter import *

# widgets = elements of the GUI like buttons, text boxes, labels, etc.
# windows = serves as a container to hold or contain these widgets

window = Tk()  # Create the main window
window.geometry("500x500")  # Set the size of the window
window.title("My First GUI Window")  # Set the title of the window

icon = PhotoImage(file='assets/windows-2360920_640.png')
window.iconphoto(True, icon)  # Set the window icon

window.config(background="#5cfcff")

window.mainloop()  # Start the GUI event loop
