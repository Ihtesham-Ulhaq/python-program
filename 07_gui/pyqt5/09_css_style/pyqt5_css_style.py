import sys
from PyQt5.QtWidgets import (QApplication, QMainWindow, QPushButton,
                             QWidget, QHBoxLayout)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.button1 = QPushButton("1")
        self.button2 = QPushButton("2")
        self.button3 = QPushButton("3")
        self.button4 = QPushButton("4")
        self.initUI()

    def initUI(self):
        central_Widget = QWidget()
        self.setCentralWidget(central_Widget)

        hbox = QHBoxLayout()

        hbox.addWidget(self.button1)
        hbox.addWidget(self.button2)
        hbox.addWidget(self.button3)
        hbox.addWidget(self.button4)

        central_Widget.setLayout(hbox)

        self.button1.setObjectName("button1")
        self.button2.setObjectName("button2")
        self.button3.setObjectName("button3")
        self.button4.setObjectName("button4")

        self.setStyleSheet("""
            QPushButton{
                font-size: 40px;
                font-family: Arial;
                padding: 15px 75px;
                margin: 25px;
                border: 2px solid;
                border-radius: 15px;
            }
            QPushButton#button1{
                background-color: #f54949;
            }
            QPushButton#button2{
                background-color: rgb(105, 245, 73);
            }
            QPushButton#button3{
                background-color: hsl(206, 90%, 62%);
            }
            QPushButton#button4{
                background-color: orange;
            }


            QPushButton#button1:hover{
                background-color: hsl(0, 90%, 82%);
            }
            QPushButton#button2:hover{
                background-color: hsl(109, 90%, 82%);
            }
            QPushButton#button3:hover{
                background-color: hsl(206, 90%, 82%);
            }
            QPushButton#button4:hover{
                background-color: hsl(26, 100%, 87%);
            }
        """)


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
