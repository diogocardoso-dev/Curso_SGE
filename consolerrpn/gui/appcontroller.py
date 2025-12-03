#classe AppController para controlar a execução do programa
from gui.rpncalc import *
from PyQt5.QtWidgets import QMainWindow
from gui.myapp import Ui_MyApp

class AppController(QMainWindow, Ui_MyApp):
    def __init__(self):
        super().__init__()

        self.setupUi(self)
        self.rpn = RPNcalc()
        self.operation = ''

        #Adicionar os numeros
        self.pushButton_1.clicked.connect(lambda: self.add_number(1))
        self.pushButton_2.clicked.connect(lambda: self.add_number(2))
        self.pushButton_3.clicked.connect(lambda: self.add_number(3))
        self.pushButton_4.clicked.connect(lambda: self.add_number(4))
        self.pushButton_5.clicked.connect(lambda: self.add_number(5))
        self.pushButton_6.clicked.connect(lambda: self.add_number(6))    
        self.pushButton_7.clicked.connect(lambda: self.add_number(7))
        self.pushButton_8.clicked.connect(lambda: self.add_number(8))
        self.pushButton_9.clicked.connect(lambda: self.add_number(9))
        self.pushButton_0.clicked.connect(lambda: self.add_number(0))

        #Operações
        self.pushButton_sum.clicked.connect(self.sum)
        self.pushButton_diff.clicked.connect(self.diff)
        self.pushButton_prod.clicked.connect(self.prod)
        self.pushButton_div.clicked.connect(self.div)

        #Calcular
        self.pushButton_enter.clicked.connect(self.calculate)


    def add_number(self, num):
        self.rpn.enterNumber(num)
        self.inputViewer.setText(self.rpn.dump())
    
    def sum(self):
        self.operation = '+'
    
    def diff(self):
        self.operation = '-'

    def prod(self):
        self.operation = '*'

    def div(self):
        self.operation = '/'

    def calculate(self):
        if self.rpn.isEmpty():
            return
              
        if self.operation == '':
            return
        
        elif self.operation == '+':
            self.rpn.selectOp_sum()
        elif self.operation == '-':
            self.rpn.selectOp_diff()
        elif self.operation == '*':
            self.rpn.selectOp_prod()
        elif self.operation == '/':
            self.rpn.selectOp_div()
        
        self.stackViewer.setPlainText(self.rpn.dump())
        self.inputViewer.setText(self.rpn.dump())

    '''
    def pollingLoop(self):
        while True:
            print("Enter a number or and operator ('q'to quit):")
            string = input()
            try:
                n = int(string)
                self.rpn.enterNumber(n)
            except:
                if string == 'q':
                    break
                elif string == '+':
                    self.rpn.selectOp_sum()
                elif string == '-':
                    self.rpn.selectOp_diff()
                elif string == '*':
                    self.rpn.selectOp_prod()
                elif string == '/':
                    self.rpn.selectOp_div()
                else:
                    print("Error: enter a valid operator!\n")
                
            print("\n-----------\n"+self.rpn.dump()+"-----------\n")'''