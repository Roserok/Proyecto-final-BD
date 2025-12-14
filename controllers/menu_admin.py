from PyQt5.QtWidgets import (
    QWidget, QPushButton, QMessageBox,
    QVBoxLayout, QHBoxLayout, QLabel
)
from PyQt5.QtCore import Qt

from controllers.clientes_controller import ClientesWindow
from controllers.colegios_controller import ColegiosWindow
from controllers.productos_controller import ProductosWindow
from controllers.proveedores_controller import ProveedoresWindow
from controllers.informes_controller import VentanaInformes
from controllers.usuarios_controller import UsuariosWindow
from controllers.materia_prima_controller import MateriaPrimaWindow
from controllers.pedidos_controller import PedidosWindow
from controllers.agregar_productos_pedido_controller import AgregarProductosPedidoWindow
from controllers.facturar_controller import FacturarWindow


class VentanaAdmin(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Panel Administrador")
        self.setGeometry(400, 200, 450, 380)

        layout_principal = QVBoxLayout()

        titulo = QLabel("PANEL ADMINISTRADOR")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("""
            font-size:20px;
            font-weight:bold;
            margin-bottom: 20px;
        """)
        layout_principal.addWidget(titulo)

        layout_columnas = QHBoxLayout()
        col_1 = QVBoxLayout()
        col_2 = QVBoxLayout()

        self.btn_clientes = QPushButton("Clientes")
        self.btn_colegios = QPushButton("Colegios")
        self.btn_productos = QPushButton("Productos")
        self.btn_materia_prima = QPushButton("Materia Prima")

        self.btn_usuarios = QPushButton("Usuarios")
        self.btn_proveedores = QPushButton("Proveedores")
        self.btn_informes = QPushButton("Informes")
        self.btn_salir = QPushButton("Cerrar Sesion")

        self.btn_pedidos = QPushButton("Crear Pedido")
        self.btn_agregar = QPushButton("Agregar productos al pedido")
        self.btn_facturar = QPushButton("Entregar / Facturar")

        botones_normales = [
            self.btn_clientes, self.btn_colegios, self.btn_productos,
            self.btn_materia_prima, self.btn_usuarios,
            self.btn_proveedores, self.btn_informes, self.btn_salir,
            self.btn_pedidos, self.btn_agregar, self.btn_facturar
        ]

        for btn in botones_normales:
            btn.setMinimumHeight(40)
            btn.setStyleSheet("""
                QPushButton {
                    font-size:14px;
                    padding:8px;
                }
            """)

        col_1.addWidget(self.btn_clientes)
        col_1.addWidget(self.btn_colegios)
        col_1.addWidget(self.btn_productos)
        col_1.addWidget(self.btn_materia_prima)
        col_1.addWidget(self.btn_usuarios)


        col_2.addWidget(self.btn_agregar)
        col_2.addWidget(self.btn_pedidos)
        col_2.addWidget(self.btn_facturar)
        col_2.addWidget(self.btn_informes)
        col_2.addWidget(self.btn_proveedores)

        layout_columnas.addLayout(col_1)
        layout_columnas.addLayout(col_2)
        layout_principal.addLayout(layout_columnas)

        self.btn_salir = QPushButton("Cerrar Sesion")
        self.btn_salir.setMinimumHeight(45)
        self.btn_salir.setStyleSheet("""
            QPushButton {
                background-color: #c0392b;
                color: white;
                font-size:15px;
                font-weight: bold;
                border-radius:6px;
            }
            QPushButton:hover {
                background-color: #e74c3c;
            }
        """)

        layout_principal.addWidget(self.btn_salir)
        self.setLayout(layout_principal)

        self.btn_clientes.clicked.connect(self.abrir_clientes)
        self.btn_colegios.clicked.connect(self.abrir_colegios)
        self.btn_productos.clicked.connect(self.abrir_productos)
        self.btn_materia_prima.clicked.connect(self.abrir_materia_prima)
        self.btn_usuarios.clicked.connect(self.abrir_usuarios)
        self.btn_proveedores.clicked.connect(self.abrir_proveedores)
        self.btn_informes.clicked.connect(self.abrir_informes)
        self.btn_salir.clicked.connect(self.cerrar_sesion)
        self.btn_pedidos.clicked.connect(self.abrir_pedidos)
        self.btn_agregar.clicked.connect(self.abrir_agregar_productos)
        self.btn_facturar.clicked.connect(self.abrir_facturar)

    def abrir_clientes(self):
        self.abrir_ventana(ClientesWindow, "Clientes")

    def abrir_colegios(self):
        self.abrir_ventana(ColegiosWindow, "Colegios")

    def abrir_productos(self):
        self.abrir_ventana(ProductosWindow, "Productos")

    def abrir_materia_prima(self):
        self.abrir_ventana(MateriaPrimaWindow, "Materia Prima")

    def abrir_usuarios(self):
        self.abrir_ventana(UsuariosWindow, "Usuarios")

    def abrir_proveedores(self):
        self.abrir_ventana(ProveedoresWindow, "Proveedores")

    def abrir_informes(self):
        self.abrir_ventana(VentanaInformes, "Informes")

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

    def abrir_ventana(self, ventana, nombre):
        try:
            self.win = ventana()
            self.win.show()
        except Exception as e:
            QMessageBox.critical(
                self,
                "Error",
                f"No se pudo abrir la ventana de {nombre}.\n\n{e}"
            )

    def abrir_pedidos(self):
        self.win = PedidosWindow()
        self.win.show()

    def abrir_agregar_productos(self):
        self.win = AgregarProductosPedidoWindow()
        self.win.show()

    def abrir_facturar(self):
        self.win = FacturarWindow()
        self.win.show()