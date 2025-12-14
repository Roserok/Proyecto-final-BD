from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QTableWidget, \
    QTableWidgetItem, QMessageBox
from db.queries import Queries

class ClientesWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Clientes")
        self.setGeometry(350, 200, 550, 450)

        self.tabla = QTableWidget(self)
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["Documento", "Nombre", "Teléfono"])
        self.tabla.resize(500, 240)
        self.tabla.move(25, 20)

        self.lbl_doc = QLabel("Documento:", self)
        self.lbl_doc.move(25, 280)
        self.txt_doc = QLineEdit(self)
        self.txt_doc.move(120, 280)

        self.lbl_nombre = QLabel("Nombre:", self)
        self.lbl_nombre.move(25, 310)
        self.txt_nombre = QLineEdit(self)
        self.txt_nombre.move(120, 310)

        self.lbl_tel = QLabel("Teléfono:", self)
        self.lbl_tel.move(25, 340)
        self.txt_tel = QLineEdit(self)
        self.txt_tel.move(120, 340)

        self.btn_add = QPushButton("Agregar", self)
        self.btn_add.move(350, 280)
        self.btn_add.clicked.connect(self.agregar)

        self.btn_mod = QPushButton("Modificar", self)
        self.btn_mod.move(350, 320)
        self.btn_mod.clicked.connect(self.modificar)

        self.btn_del = QPushButton("Eliminar", self)
        self.btn_del.move(350, 360)
        self.btn_del.clicked.connect(self.eliminar)

        # cuando el usuario haga click en la fila, cargar en los inputs
        self.tabla.cellClicked.connect(self.cargar_seleccion)

        self.cargar_tabla()

    def cargar_tabla(self):
        datos = Queries.obtener_clientes()
        self.tabla.setRowCount(len(datos))
        for i, fila in enumerate(datos):
            for j, val in enumerate(fila):
                self.tabla.setItem(i, j, QTableWidgetItem(str(val)))

    def agregar(self):
        d = self.txt_doc.text().strip()
        n = self.txt_nombre.text().strip()
        t = self.txt_tel.text().strip()
        if not d or not n:
            QMessageBox.warning(self, "Error", "Documento y nombre son obligatorios")
            return
        try:
            Queries.agregar_cliente(d, n, t)
            QMessageBox.information(self, "OK", "Cliente agregado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar: {e}")

    def modificar(self):
        d = self.txt_doc.text().strip()
        n = self.txt_nombre.text().strip()
        t = self.txt_tel.text().strip()
        if not d or not n:
            QMessageBox.warning(self, "Error", "Documento y nombre son obligatorios")
            return
        try:
            Queries.modificar_cliente(d, n, t)
            QMessageBox.information(self, "OK", "Cliente modificado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo modificar: {e}")

    def eliminar(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Error", "Seleccione una fila para eliminar")
            return
        doc = self.tabla.item(fila, 0).text()
        resp = QMessageBox.question(self, "Confirmar", f"¿Eliminar cliente {doc}?", QMessageBox.Yes | QMessageBox.No)
        if resp == QMessageBox.Yes:
            try:
                Queries.eliminar_cliente(doc)
                QMessageBox.information(self, "OK", "Cliente eliminado")
                self.cargar_tabla()
                self.limpiar_inputs()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo eliminar: {e}")

    def cargar_seleccion(self, row, col):
        # cargar los datos de la fila seleccionada en los inputs
        self.txt_doc.setText(self.tabla.item(row, 0).text())
        self.txt_nombre.setText(self.tabla.item(row, 1).text())
        self.txt_tel.setText(self.tabla.item(row, 2).text())

    def limpiar_inputs(self):
        self.txt_doc.clear()
        self.txt_nombre.clear()
        self.txt_tel.clear()
