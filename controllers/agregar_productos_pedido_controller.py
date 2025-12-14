from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
from db.queries import Queries


class AgregarProductosPedidoWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Agregar productos al pedido")
        self.setGeometry(420, 250, 420, 260)

        self.lbl_pedido = QLabel("Número Pedido:", self)
        self.lbl_pedido.move(20, 40)
        self.txt_pedido = QLineEdit(self)
        self.txt_pedido.move(170, 40)

        self.lbl_prod = QLabel("Código Producto:", self)
        self.lbl_prod.move(20, 80)
        self.txt_prod = QLineEdit(self)
        self.txt_prod.move(170, 80)

        self.lbl_cant = QLabel("Cantidad:", self)
        self.lbl_cant.move(20, 120)
        self.txt_cant = QLineEdit(self)
        self.txt_cant.move(170, 120)

        self.btn = QPushButton("Agregar al pedido", self)
        self.btn.move(140, 180)
        self.btn.clicked.connect(self.agregar)

    def agregar(self):
        try:
            pedido = int(self.txt_pedido.text().strip())
            producto = int(self.txt_prod.text().strip())
            cantidad = int(self.txt_cant.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Datos inválidos")
            return

        if cantidad <= 0:
            QMessageBox.warning(self, "Error", "La cantidad debe ser mayor que cero")
            return

        try:
            Queries.agregar_producto_a_pedido(pedido, producto, cantidad)
            QMessageBox.information(self, "OK", "Producto agregado al pedido")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar: {e}")

