import sys
from PyQt5.QtWidgets import QApplication
from appcontroller import AppController

if __name__ == '__main__':
    app = QApplication(sys.argv)
    w = AppController()
    w.show()
    app.exec_()