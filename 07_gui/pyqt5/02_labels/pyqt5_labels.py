
import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtCore import Qt  # for alignment of text


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 150, 700, 500)

        label = QLabel("Bouni!!", self)
        label.setFont(QFont("Arial", 30))
        label.setGeometry(0, 0, 500, 100)
        # can also use hexadecimal or RGB values in color
        # from color picker
        'label.setStyleSheet("color: green")'
        # its similer to css and html font styling
        label.setStyleSheet("color: #e5f507;"
                            "background-color: #e30505;"
                            "font-weight: bold;"
                            "font-style: italic;"
                            "text-decoration: underline")
        # label.setAlignment(Qt.AlignTop)   # vertically Top
        # label.setAlignment(Qt.AlignBottom)  # vertically Bottom
        # label.setAlignment(Qt.AlignVCenter)  # vertically Center

        # label.setAlignment(Qt.AlignRight)  # Horizontllly Right
        # label.setAlignment(Qt.AlignHCenter)  # Horizontllly Center
        # label.setAlignment(Qt.AlignLeft)  # Horizontllly Left

        # label.setAlignment(Qt.AlignHCenter | Qt.AlignTop) # Center & Top
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignBottom) # Center & Bottom
        # label.setAlignment(Qt.AlignHCenter | Qt.AlignVCenter) # Center & Bottom

        label.setAlignment(Qt.AlignCenter)  # Center & center


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
