import sys
from PyQt5.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt5.QtCore import Qt


#--------------Utilidade-----------------#
"""
Código utilizado para converter .ui -> .py: pyuic5 myapp.ui -o myapp_ui.py
Criando um exe:
Com DLL:
pyinstaller --noconsole main.py
Arquivo único:
pyinstaller --onefile --noupx --windowed --icon=icon.ico -n EXANAME main.py
--onefile: argumento pra gerar um único arquivo
--noupx: dispensa o uso de UPX. Esse é opcional, assim como os demais abaixo.
    Alguns forúns dizem que ajuda na demora para o arquivo abrir.
--windowed: funciona como o --noconsole, escondendo o console que aparece por padrão
--icon: adiciona um ícone personalizado ao executável
"""

class AppWindow(QMainWindow):
    def _init__(self):
        #Window initialization
        super(AppWindow, self).__init__()

        self.setGeometry(100,100,200,50)
        self.setWindowTitle("PyQt")
        self.label = QLabel(self)
        self.label.setText("Hello World")
        self.label.setAlignment(Qt.AlignCenter)
        self.setCentralWidget(self.label)


def main():
    app = QApplication(sys.argv)
    w = AppWindow()
    w.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()