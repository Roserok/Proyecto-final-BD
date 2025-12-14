from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
from db.queries import Queries


class FacturarWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Entregar / Facturar Pedido")
        self.setGeometry(420, 240, 420, 260)

        self.lbl_fact = QLabel("Número Factura:", self)
        self.lbl_fact.move(20, 40)
        self.txt_fact = QLineEdit(self)
        self.txt_fact.move(160, 40)

        self.lbl_pedido = QLabel("Número Pedido:", self)
        self.lbl_pedido.move(20, 80)
        self.txt_pedido = QLineEdit(self)
        self.txt_pedido.move(160, 80)

        self.btn = QPushButton("Generar Factura", self)
        self.btn.move(140, 150)
        self.btn.clicked.connect(self.facturar)

    def facturar(self):
        try:
            num_fact = int(self.txt_fact.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Número de factura inválido")
            return

        try:
            num_pedido = int(self.txt_pedido.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Número de pedido inválido")
            return

        try:
            Queries.facturar_pedido(num_fact, num_pedido)
            QMessageBox.information(self, "OK", "Factura generada y pedido entregado")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo facturar: {e}")
