from PyQt5.QtWidgets import QMainWindow
from scripts.myapp import Ui_MyApp


class AppController(QMainWindow, Ui_MyApp):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        #Connecting the signal
        self.calculateButton.clicked.connect(self.calculate)

    def calculate(self):
        try:
            a = float(self.firstNumber.text())
            b = float(self.secudButton.text())
            result = a + b
            self.resultButton.setText(str(result))
        except ValueError:
            self.resultButton.setText("Invalid input")