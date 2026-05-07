import sys

from PyQt5.QtWidgets import QApplication, QMainWindow, QCheckBox
from PyQt5.QtCore import Qt


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setGeometry(400, 150, 700, 500)
        self.checkbox = QCheckBox("Are You Sparrow?", self)
        self.initUI()

    def initUI(self):
        self.checkbox.setGeometry(10, 0, 500, 100)
        self.checkbox.setStyleSheet("font-size: 30px;"
                                    "font-family: Arial;")
        self.checkbox.setChecked(False)

        self.checkbox.stateChanged.connect(self.checkbox_changed)
        # checkbox.*signal*.connect(*slot*)

    def checkbox_changed(self, state):
        # print(state) to get states value
        # which is:
        # 0 - unchecked
        # 1 - partially checked
        # 2 - checked
        # if state == 2:
        # print("OUCH!! OUCH!!")
        # but we do it as below for more readality

        if state == Qt.Checked:
            print("OUCH!! OUCH!!")
        else:
            print("Sorry! You are not Sigma!")


def main():
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
