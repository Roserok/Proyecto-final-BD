from PyQt5.QtWidgets import QWidget, QLineEdit, QPushButton, QLabel, QMessageBox
from db.queries import Queries
from controllers.menu_admin import VentanaAdmin
from controllers.menu_vendedor import VentanaVendedor

class LoginWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Login - Confecciones")
        self.setGeometry(450, 200, 350, 200)

        self.lbl_user = QLabel("Usuario:", self)
        self.lbl_user.move(40, 40)

        self.txt_user = QLineEdit(self)
        self.txt_user.move(120, 40)
        self.txt_user.resize(150, 25)

        self.lbl_pass = QLabel("Contraseña:", self)
        self.lbl_pass.move(40, 80)

        self.txt_pass = QLineEdit(self)
        self.txt_pass.setEchoMode(QLineEdit.Password)
        self.txt_pass.move(120, 80)
        self.txt_pass.resize(150, 25)

        self.btn_login = QPushButton("Ingresar", self)
        self.btn_login.move(120, 130)
        self.btn_login.clicked.connect(self.login)

    def login(self):
        user = self.txt_user.text()
        pwd = self.txt_pass.text()

        rol = Queries.verificar_usuario(user, pwd)

        if rol is None:
            QMessageBox.warning(self, "Error", "Usuario o contraseña incorrectos")
            return

        # PARA QUE NO SE CIERRE LA VENTANA NUEVA:
        if rol[0] == 1:  # administrador
            self.ventana = VentanaAdmin()
        else:
            self.ventana = VentanaVendedor()

        self.ventana.show()
        self.close()
