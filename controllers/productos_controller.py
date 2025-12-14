from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QTableWidget, \
    QTableWidgetItem, QMessageBox
from db.queries import Queries


class ProductosWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Productos Terminados")
        self.setGeometry(350, 200, 700, 520)

        self.tabla = QTableWidget(self)
        self.tabla.setColumnCount(6)
        self.tabla.setHorizontalHeaderLabels(
            ["Código", "Descripción", "Talla", "Sexo", "Precio", "Stock"]
        )
        self.tabla.resize(650, 260)
        self.tabla.move(25, 20)

        # inputs para CRUD
        self.lbl_cod = QLabel("Código:", self)
        self.lbl_cod.move(25, 300)
        self.txt_cod = QLineEdit(self)
        self.txt_cod.move(120, 300)

        self.lbl_desc = QLabel("Descripción:", self)
        self.lbl_desc.move(25, 330)
        self.txt_desc = QLineEdit(self)
        self.txt_desc.move(120, 330)
        self.txt_desc.resize(220, 25)

        self.lbl_talla = QLabel("Talla:", self)
        self.lbl_talla.move(25, 360)
        self.txt_talla = QLineEdit(self)
        self.txt_talla.move(120, 360)

        self.lbl_sexo = QLabel("Sexo:", self)
        self.lbl_sexo.move(25, 390)
        self.txt_sexo = QLineEdit(self)
        self.txt_sexo.move(120, 390)

        self.lbl_precio = QLabel("Precio:", self)
        self.lbl_precio.move(350, 300)
        self.txt_precio = QLineEdit(self)
        self.txt_precio.move(420, 300)

        self.lbl_exist = QLabel("Existencia:", self)
        self.lbl_exist.move(350, 330)
        self.txt_exist = QLineEdit(self)
        self.txt_exist.move(420, 330)

        self.lbl_pieza = QLabel("ID Pieza:", self)
        self.lbl_pieza.move(350, 360)
        self.txt_pieza = QLineEdit(self)
        self.txt_pieza.move(420, 360)

        # botones CRUD
        self.btn_add = QPushButton("Agregar Producto", self)
        self.btn_add.move(120, 420)
        self.btn_add.clicked.connect(self.agregar_producto)

        self.btn_mod = QPushButton("Modificar Producto", self)
        self.btn_mod.move(260, 420)
        self.btn_mod.clicked.connect(self.modificar_producto)

        self.btn_del = QPushButton("Eliminar Producto", self)
        self.btn_del.move(420, 420)
        self.btn_del.clicked.connect(self.eliminar_producto)

        # actualización de stock (existente)
        self.lbl_cant = QLabel("Sumar stock:", self)
        self.lbl_cant.move(25, 470)
        self.txt_cant = QLineEdit(self)
        self.txt_cant.move(120, 470)

        self.btn_stock = QPushButton("Actualizar stock", self)
        self.btn_stock.move(300, 465)
        self.btn_stock.clicked.connect(self.actualizar_stock)

        self.tabla.cellClicked.connect(self.cargar_seleccion)
        self.cargar_tabla()

    def cargar_tabla(self):
        datos = Queries.obtener_productos()
        self.tabla.setRowCount(len(datos))
        for i, fila in enumerate(datos):
            for j, val in enumerate(fila):
                self.tabla.setItem(i, j, QTableWidgetItem(str(val)))

    def agregar_producto(self):
        try:
            cod = int(self.txt_cod.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Código debe ser numérico")
            return
        desc = self.txt_desc.text().strip()
        talla = self.txt_talla.text().strip()
        sexo = self.txt_sexo.text().strip()
        try:
            precio = float(self.txt_precio.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Precio inválido")
            return
        try:
            existencia = int(self.txt_exist.text().strip())
        except:
            existencia = 0
        try:
            pieza = int(self.txt_pieza.text().strip())
        except:
            pieza = None

        if not desc:
            QMessageBox.warning(self, "Error", "Descripción obligatoria")
            return

        try:
            Queries.agregar_producto(cod, desc, talla, sexo, precio, 'Disponible', existencia, pieza)
            QMessageBox.information(self, "OK", "Producto agregado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar: {e}")

    def modificar_producto(self):
        try:
            cod = int(self.txt_cod.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Código debe ser numérico")
            return
        desc = self.txt_desc.text().strip()
        talla = self.txt_talla.text().strip()
        sexo = self.txt_sexo.text().strip()
        try:
            precio = float(self.txt_precio.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Precio inválido")
            return
        try:
            Queries.modificar_producto(cod, desc, talla, sexo, precio, 'Disponible')
            QMessageBox.information(self, "OK", "Producto modificado")
            self.cargar_tabla()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo modificar: {e}")

    def eliminar_producto(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Error", "Seleccione una fila")
            return
        cod = int(self.tabla.item(fila, 0).text())
        resp = QMessageBox.question(
            self, "Confirmar",
            f"Eliminar producto {cod}?",
            QMessageBox.Yes | QMessageBox.No
        )
        if resp == QMessageBox.Yes:
            try:
                Queries.eliminar_producto(cod)
                QMessageBox.information(self, "OK", "Producto eliminado")
                self.cargar_tabla()
                self.limpiar_inputs()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo eliminar: {e}")

    def actualizar_stock(self):
        try:
            cod = int(self.txt_cod.text().strip())
            cant = int(self.txt_cant.text().strip())
        except:
            QMessageBox.warning(self, "Error", "Código y cantidad deben ser numéricos")
            return
        try:
            Queries.actualizar_stock(cod, cant)
            QMessageBox.information(self, "OK", "Stock actualizado")
            self.cargar_tabla()
            self.txt_cant.clear()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo actualizar stock: {e}")

    def cargar_seleccion(self, row, col):
        self.txt_cod.setText(self.tabla.item(row, 0).text())
        self.txt_desc.setText(self.tabla.item(row, 1).text())
        self.txt_talla.setText(self.tabla.item(row, 2).text())
        self.txt_sexo.setText(self.tabla.item(row, 3).text())
        self.txt_precio.setText(self.tabla.item(row, 4).text())
        self.txt_exist.setText(self.tabla.item(row, 5).text())

    def limpiar_inputs(self):
        self.txt_cod.clear()
        self.txt_desc.clear()
        self.txt_talla.clear()
        self.txt_sexo.clear()
        self.txt_precio.clear()
        self.txt_exist.clear()
        self.txt_pieza.clear()
