from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QMessageBox
from db.queries import Queries
from datetime import datetime


class PedidosWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Crear Pedido")
        self.setGeometry(400, 200, 440, 430)

        self.lbl_pedido = QLabel("Número Pedido:", self)
        self.lbl_pedido.move(20, 40)
        self.txt_pedido = QLineEdit(self)
        self.txt_pedido.move(170, 40)

        self.lbl_doc = QLabel("Cliente (doc):", self)
        self.lbl_doc.move(20, 80)
        self.txt_doc = QLineEdit(self)
        self.txt_doc.move(170, 80)

        self.lbl_usuario = QLabel("ID Usuario:", self)
        self.lbl_usuario.move(20, 120)
        self.txt_usuario = QLineEdit(self)
        self.txt_usuario.move(170, 120)

        self.lbl_abono = QLabel("Abono:", self)
        self.lbl_abono.move(20, 160)
        self.txt_abono = QLineEdit(self)
        self.txt_abono.move(170, 160)

        self.lbl_estado = QLabel("Estado:", self)
        self.lbl_estado.move(20, 200)
        self.txt_estado = QLineEdit(self)
        self.txt_estado.move(170, 200)
        self.txt_estado.setText("Encargado")

        # ✅ NUEVO (requisito PDF): fecha probable de entrega (YYYY-MM-DD)
        self.lbl_entrega = QLabel("Fecha Entrega (YYYY-MM-DD):", self)
        self.lbl_entrega.move(20, 240)
        self.txt_entrega = QLineEdit(self)
        self.txt_entrega.move(170, 265)
        self.txt_entrega.resize(200, 25)

        # ✅ NUEVO (requisito PDF): anotaciones / medidas (texto libre)
        self.lbl_medidas = QLabel("Medidas / Anotaciones:", self)
        self.lbl_medidas.move(20, 300)
        self.txt_medidas = QLineEdit(self)
        self.txt_medidas.move(170, 300)
        self.txt_medidas.resize(240, 25)

        self.btn_crear = QPushButton("Registrar Pedido", self)
        self.btn_crear.move(150, 350)
        self.btn_crear.clicked.connect(self.crear)

    def crear(self):
        # -------- VALIDACIONES --------
        try:
            num = int(self.txt_pedido.text())
        except:
            QMessageBox.warning(self, "Error", "Número de pedido inválido")
            return

        cliente = self.txt_doc.text().strip()
        if not cliente:
            QMessageBox.warning(self, "Error", "Cliente es obligatorio")
            return

        try:
            usuario = int(self.txt_usuario.text())
        except:
            QMessageBox.warning(self, "Error", "ID Usuario inválido")
            return

        try:
            abono = float(self.txt_abono.text()) if self.txt_abono.text().strip() else 0.0
        except:
            QMessageBox.warning(self, "Error", "Abono inválido")
            return

        estado = self.txt_estado.text().strip() or "Encargado"

        # -------- NUEVOS CAMPOS --------
        fecha = datetime.now()

        fecha_entrega = None
        if self.txt_entrega.text().strip():
            try:
                fecha_entrega = datetime.strptime(self.txt_entrega.text().strip(), "%Y-%m-%d")
            except:
                QMessageBox.warning(self, "Error", "Fecha entrega inválida (usa YYYY-MM-DD)")
                return

        medidas = self.txt_medidas.text().strip() or None

        # -------- INSERT --------
        try:
            Queries.crear_pedido(num, fecha, fecha_entrega, estado, abono, medidas, cliente, usuario)
            QMessageBox.information(self, "OK", "Pedido creado")
            self.close()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo crear pedido: {e}")
