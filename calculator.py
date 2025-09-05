import sys
from PyQt5.QtWidgets import QApplication, QMainWindow
from PyQt5.uic import loadUi

class MyWindow(QMainWindow):
    def __init__(self):
        super(MyWindow, self).__init__()
        # Load the UI file
        loadUi('calculator.ui', self)
        self.button_one.clicked.connect(lambda : self.method_number("1"))
        self.button_two.clicked.connect(lambda : self.method_number("2"))
        self.button_three.clicked.connect(lambda : self.method_number("3"))
        self.button_four.clicked.connect(lambda : self.method_number("4"))
        self.button_five.clicked.connect(lambda : self.method_number("5"))
        self.button_six.clicked.connect(lambda : self.method_number("6"))
        self.button_seven.clicked.connect(lambda : self.method_number("7"))
        self.button_eight.clicked.connect(lambda : self.method_number("8"))
        self.button_nine.clicked.connect(lambda : self.method_number("9"))
        self.button_zero.clicked.connect(lambda : self.method_number("0"))
        self.addition_button.clicked.connect(lambda : self.method_operator("+"))
        self.subtract_button.clicked.connect(lambda : self.method_operator("-"))
        self.divide_button.clicked.connect(lambda : self.method_operator("/"))
        self.multiply_button.clicked.connect(lambda : self.method_operator("*"))
        self.clear_button.clicked.connect(self.clear_method)
        self.del_button.clicked.connect(self.del_method)
        self.result_button.clicked.connect(self.result_method)

    def clear_method(self):
        self.label.setText("0")

    def del_method(self):
        text = self.label.text()
        if text == "0":
            pass
        else:
            self.label.setText(text[:-1])

    def method_number(self, num):
        text = self.label.text()
        if text == "0":
            self.label.setText(num)
        else:
            self.label.setText(text+num)

    def method_operator(self, operator):
        text = self.label.text()
        if text.endswith(("+", "-", "*", "/")):
            self.label.setText(text[:-1]+operator)
        else:
            self.label.setText(text+operator)

    def result_method(self):
        text = self.label.text()
        if text.endswith(("+", "-", "*", "/")):
            text = text[:-1]
        result = eval(text)
        self.label.setText(str(result))


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = MyWindow()
    window.show()
    sys.exit(app.exec_())
