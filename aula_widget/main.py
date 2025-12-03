import sys
from PyQt5.QtWidgets import QApplication
from appcontroller import AppController

if __name__ == "__main__":
    app = QApplication(sys.argv)
    ctrl = AppController()
    ctrl.show()
    app.exec_()