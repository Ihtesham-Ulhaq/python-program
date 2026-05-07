
# PyQt5 introduction
# first install it using pip command

import sys
# provides access to variables used or maintained by
# the interpreter and to functions that interacts
# strongly with the interpreter. it is always available

from PyQt5.QtWidgets import QApplication, QMainWindow
# for windows Icon
from PyQt5.QtGui import QIcon


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("My first GUI")
        # self.setGeometry(x ,y , width , height)
        self.setGeometry(400, 150, 700, 500)
        self.setWindowIcon(QIcon("cat.jpeg"))


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())   # exec_() & exec() works same but exce() is
#                             for old code bases

# sys.argv is like a default system list or a list of string
# you can also use empty list [] instead of it
# but it will not be future proof and might
# cause problem or not run on different devices
# so to make it future proof we used sys.argv


"""sys.argv in Python is a list that holds the command-line arguments
passed to a Python script when it is executed. It is part of the sys module,
which provides access to system-specific parameters and functions.
Key characteristics of sys.argv:
1. List of Strings:
            sys.argv is a list where each element is a
            string representing a command-line argument.
2.First Element is Script Name:
            sys.argv[0] always contains the name of the Python script being
            executed.Subsequent Elements are Arguments: sys.argv[1] and
            subsequent elements contain the actual arguments provided
            by the user after the script name.
3.Immutability:
            While sys.argv is a list, its elements cannot be directly
            modified after being captured from the command line. Attempting to
            modify them will raise a TypeError."""


if __name__ == "__main__":
    main()
