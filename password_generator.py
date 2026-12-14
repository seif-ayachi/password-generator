import secrets
import sys 

from PySide6.QtCore import Qt

from PySide6.QtWidgets import(
    QApplication, QMainWindow,
    QLabel, QPushButton,
    QLineEdit, QVBoxLayout, QWidget,QMenu,QHBoxLayout
)




class Window(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("password generator")
        self.resize(400,400)
        self.button = QPushButton("generate a button")
        
        self.input = QLineEdit()
        

        self.main_widget = QWidget()

        self.setCentralWidget(self.main_widget)

        self.layout1 = QHBoxLayout()
        self.layout2 = QVBoxLayout()


        msg = QLabel("input passwor lenght")

        self.output = QLabel("halloo")

        self.layout1.addWidget(msg)
        self.layout1.addWidget(self.input)

        self.layout2.addLayout(self.layout1)

        self.layout2.addWidget(self.button)
        self.layout2.addWidget(self.output)

        self.main_widget.setLayout(self.layout2)

        self.button.clicked.connect(self.generate)


        self.setStyleSheet("""
            QMainWindow {
                background-color: #111827;
                color:white;
            }
            QLabel{color:white;
            }

        """)

    def generate(self):
         try:
            n= int(self.input.text())
                 
            if not (12<=n<=16):
                self.output.setText("lenght (12-16)")
                return

            password=passwordgenerator(n)

            self.output.setText(password)
            
        
         except ValueError:
             self.output.setText("numbers only")
                 
                 
                 

        




def passwordgenerator(n):
     s1 = []
     
     s2 = []
     
     special = "!@#$%^&*()-_=+[];:,.?/"
     
     
     numbers = "0123456789"
        
     
     s3 = list(special)
     
     s4 = list(numbers)
     
     
     for i in range (26):
     
         
         s1.append(chr(i+65));
     
     
         s2.append(chr(i+97));
     
     
     carac = s1 + s2 + s3 + s4
     
     password=[]
     
     password.append(secrets.choice(s1))
     password.append(secrets.choice(s2))
     password.append(secrets.choice(s3))
     password.append(secrets.choice(s4))
     
     
     
     
     for i in range (n-4):
         password.append(secrets.choice(carac))
     secrets.SystemRandom().shuffle(password)
     password="".join(password)
     return password




app = QApplication(sys.argv)

window = Window()
window.show()

app.exec()