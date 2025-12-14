from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QTableWidget, \
    QTableWidgetItem, QMessageBox
from db.queries import Queries

class ProveedoresWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Proveedores")
        self.setGeometry(350, 200, 600, 460)

        self.tabla = QTableWidget(self)
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(["NIT", "Nombre", "Teléfono"])
        self.tabla.resize(540, 240)
        self.tabla.move(25, 20)

        self.lbl_id = QLabel("NIT:", self)
        self.lbl_id.move(25, 280)
        self.txt_id = QLineEdit(self)
        self.txt_id.move(120, 280)

        self.lbl_nom = QLabel("Nombre:", self)
        self.lbl_nom.move(25, 310)
        self.txt_nom = QLineEdit(self)
        self.txt_nom.move(120, 310)

        self.lbl_tel = QLabel("Teléfono:", self)
        self.lbl_tel.move(25, 340)
        self.txt_tel = QLineEdit(self)
        self.txt_tel.move(120, 340)

        self.btn_add = QPushButton("Agregar", self)
        self.btn_add.move(400, 280)
        self.btn_add.clicked.connect(self.agregar)

        self.btn_mod = QPushButton("Modificar", self)
        self.btn_mod.move(400, 320)
        self.btn_mod.clicked.connect(self.modificar)

        self.btn_del = QPushButton("Eliminar", self)
        self.btn_del.move(400, 360)
        self.btn_del.clicked.connect(self.eliminar)

        self.tabla.cellClicked.connect(self.cargar_seleccion)
        self.cargar_tabla()

    def cargar_tabla(self):
        datos = Queries.obtener_proveedores()
        self.tabla.setRowCount(len(datos))
        for i, fila in enumerate(datos):
            for j, val in enumerate(fila):
                self.tabla.setItem(i, j, QTableWidgetItem(str(val)))

    def agregar(self):
        nit = self.txt_id.text().strip()
        nombre = self.txt_nom.text().strip()
        tel = self.txt_tel.text().strip()
        if not nit or not nombre:
            QMessageBox.warning(self, "Error", "NIT y nombre son obligatorios")
            return
        try:
            Queries.agregar_proveedor(nit, nombre, tel)
            QMessageBox.information(self, "OK", "Proveedor agregado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar: {e}")

    def modificar(self):
        nit = self.txt_id.text().strip()
        nombre = self.txt_nom.text().strip()
        tel = self.txt_tel.text().strip()
        if not nit or not nombre:
            QMessageBox.warning(self, "Error", "NIT y nombre son obligatorios")
            return
        try:
            Queries.modificar_proveedor(nit, nombre, tel)
            QMessageBox.information(self, "OK", "Proveedor modificado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo modificar: {e}")

    def eliminar(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Error", "Seleccione una fila")
            return
        nit = self.tabla.item(fila, 0).text()
        resp = QMessageBox.question(self, "Confirmar", f"Eliminar proveedor {nit}?", QMessageBox.Yes | QMessageBox.No)
        if resp == QMessageBox.Yes:
            try:
                Queries.eliminar_proveedor(nit)
                QMessageBox.information(self, "OK", "Proveedor eliminado")
                self.cargar_tabla()
                self.limpiar_inputs()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo eliminar: {e}")

    def cargar_seleccion(self, row, col):
        self.txt_id.setText(self.tabla.item(row, 0).text())
        self.txt_nom.setText(self.tabla.item(row, 1).text())
        self.txt_tel.setText(self.tabla.item(row, 2).text())

    def limpiar_inputs(self):
        self.txt_id.clear()
        self.txt_nom.clear()
        self.txt_tel.clear()
