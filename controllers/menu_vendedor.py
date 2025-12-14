from PyQt5.QtWidgets import (
    QWidget, QPushButton, QLabel,
    QVBoxLayout, QHBoxLayout, QMessageBox
)
from PyQt5.QtCore import Qt

from controllers.pedidos_controller import PedidosWindow
from controllers.facturar_controller import FacturarWindow
from controllers.agregar_productos_pedido_controller import AgregarProductosPedidoWindow


class VentanaVendedor(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Panel Vendedor")
        self.setGeometry(450, 250, 420, 320)

        # ================= LAYOUT PRINCIPAL =================
        layout_principal = QVBoxLayout()

        # ---------------- TITULO ----------------
        titulo = QLabel("PANEL VENDEDOR")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            margin-bottom:15px;
        """)
        layout_principal.addWidget(titulo)

        # ================= BOTONES =================
        layout_botones = QVBoxLayout()

        self.btn_pedidos = QPushButton("Crear Pedido")
        self.btn_agregar = QPushButton("Agregar productos al pedido")
        self.btn_facturar = QPushButton("Entregar / Facturar")
        self.btn_salir = QPushButton("Cerrar Sesion")

        for btn in [self.btn_pedidos, self.btn_agregar, self.btn_facturar]:
            btn.setMinimumHeight(40)
            btn.setStyleSheet("""
                QPushButton {
                    background-color:#3498db;
                    color:white;
                    font-size:14px;
                    padding:8px;
                    border-radius:6px;
                }
                QPushButton:hover {
                    background-color:#2980b9;
                }
            """)

        self.btn_salir.setMinimumHeight(40)
        self.btn_salir.setStyleSheet("""
            QPushButton {
                background-color:#c0392b;
                color:white;
                font-size:14px;
                padding:8px;
                border-radius:6px;
            }
            QPushButton:hover {
                background-color:#e74c3c;
            }
        """)

        layout_botones.addWidget(self.btn_pedidos)
        layout_botones.addWidget(self.btn_agregar)
        layout_botones.addWidget(self.btn_facturar)
        layout_botones.addWidget(self.btn_salir)

        layout_principal.addLayout(layout_botones)
        self.setLayout(layout_principal)

        # ================= CONEXIONES =================
        self.btn_pedidos.clicked.connect(self.abrir_pedidos)
        self.btn_agregar.clicked.connect(self.abrir_agregar_productos)
        self.btn_facturar.clicked.connect(self.abrir_facturar)
        self.btn_salir.clicked.connect(self.cerrar_sesion)

    # ================= METODOS =================
    def cerrar_sesion(self):
        respuesta = QMessageBox.question(
            self,
            "Cerrar sesión",
            "¿Está seguro que desea cerrar sesión?",
            QMessageBox.Yes | QMessageBox.No,
            QMessageBox.No
        )

        if respuesta == QMessageBox.Yes:
            from controllers.login_controller import LoginWindow
            self.login = LoginWindow()
            self.login.show()
            self.close()
    def abrir_pedidos(self):
        self.win = PedidosWindow()
        self.win.show()

    def abrir_agregar_productos(self):
        self.win = AgregarProductosPedidoWindow()
        self.win.show()

    def abrir_facturar(self):
        self.win = FacturarWindow()
        self.win.show()
