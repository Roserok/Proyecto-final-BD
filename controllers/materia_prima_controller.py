from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from db.queries import Queries


class MateriaPrimaWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Materia Prima")
        self.setGeometry(350, 200, 650, 460)

        # ================= TABLA =================
        self.tabla = QTableWidget(self)
        self.tabla.setColumnCount(5)
        self.tabla.setHorizontalHeaderLabels(
            ["Código", "Tipo", "Descripción", "Cantidad", "Unidad"]
        )
        self.tabla.resize(600, 240)
        self.tabla.move(25, 20)

        # ================= CAMPOS =================
        self.lbl_cod = QLabel("Código:", self)
        self.lbl_cod.move(25, 280)
        self.txt_cod = QLineEdit(self)
        self.txt_cod.move(130, 280)

        self.lbl_tipo = QLabel("Tipo:", self)
        self.lbl_tipo.move(25, 310)
        self.txt_tipo = QLineEdit(self)
        self.txt_tipo.move(130, 310)

        self.lbl_desc = QLabel("Descripción:", self)
        self.lbl_desc.move(25, 340)
        self.txt_desc = QLineEdit(self)
        self.txt_desc.move(130, 340)

        self.lbl_cant = QLabel("Cantidad:", self)
        self.lbl_cant.move(25, 370)
        self.txt_cant = QLineEdit(self)
        self.txt_cant.move(130, 370)

        self.lbl_uni = QLabel("Unidad:", self)
        self.lbl_uni.move(25, 400)
        self.txt_uni = QLineEdit(self)
        self.txt_uni.move(130, 400)

        # ================= BOTONES =================
        self.btn_agregar = QPushButton("Agregar", self)
        self.btn_agregar.move(470, 280)
        self.btn_agregar.clicked.connect(self.agregar)

        self.btn_modificar = QPushButton("Modificar", self)
        self.btn_modificar.move(470, 330)
        self.btn_modificar.clicked.connect(self.modificar)

        self.btn_eliminar = QPushButton("Eliminar", self)
        self.btn_eliminar.move(470, 380)
        self.btn_eliminar.clicked.connect(self.eliminar)

        self.tabla.cellClicked.connect(self.cargar_seleccion)
        self.cargar_tabla()

    # ================= TABLA =================
    def cargar_tabla(self):
        datos = Queries.obtener_materias_primas()
        self.tabla.setRowCount(len(datos))
        for i, fila in enumerate(datos):
            for j, val in enumerate(fila):
                self.tabla.setItem(i, j, QTableWidgetItem(str(val)))

    # ================= CRUD =================
    def agregar(self):
        try:
            cod = int(self.txt_cod.text())
            cant = int(self.txt_cant.text())
        except:
            QMessageBox.warning(self, "Error", "Código y cantidad deben ser numéricos")
            return

        if not self.txt_tipo.text().strip():
            QMessageBox.warning(self, "Error", "Tipo obligatorio")
            return

        Queries.agregar_materia_prima(
            cod,
            self.txt_tipo.text(),
            self.txt_desc.text(),
            cant,
            self.txt_uni.text()
        )

        self.cargar_tabla()
        self.limpiar_inputs()

    def modificar(self):
        try:
            cod = int(self.txt_cod.text())
            cant = int(self.txt_cant.text())
        except:
            QMessageBox.warning(self, "Error", "Código y cantidad deben ser numéricos")
            return

        Queries.modificar_materia_prima(
            cod,
            self.txt_tipo.text(),
            self.txt_desc.text(),
            cant,
            self.txt_uni.text()
        )
        self.cargar_tabla()
        self.limpiar_inputs()

    def eliminar(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Error", "Seleccione una fila")
            return

        cod = int(self.tabla.item(fila, 0).text())
        Queries.eliminar_materia_prima(cod)
        self.cargar_tabla()
        self.limpiar_inputs()

    def cargar_seleccion(self, row, col):
        self.txt_cod.setText(self.tabla.item(row, 0).text())
        self.txt_tipo.setText(self.tabla.item(row, 1).text())
        self.txt_desc.setText(self.tabla.item(row, 2).text())
        self.txt_cant.setText(self.tabla.item(row, 3).text())
        self.txt_uni.setText(self.tabla.item(row, 4).text())

    def limpiar_inputs(self):
        self.txt_cod.clear()
        self.txt_tipo.clear()
        self.txt_desc.clear()
        self.txt_cant.clear()
        self.txt_uni.clear()
