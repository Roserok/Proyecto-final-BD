from PyQt5.QtWidgets import (
    QWidget, QLabel, QLineEdit, QPushButton,
    QTableWidget, QTableWidgetItem, QMessageBox
)
from db.queries import Queries


class UsuariosWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Gestión de Usuarios")
        self.setGeometry(350, 200, 600, 460)

        # ================= TABLA =================
        self.tabla = QTableWidget(self)
        self.tabla.setColumnCount(3)
        self.tabla.setHorizontalHeaderLabels(
            ["ID Usuario", "Nombre Usuario", "Rol"]
        )
        self.tabla.resize(540, 240)
        self.tabla.move(25, 20)

        # ================= CAMPOS =================
        self.lbl_id = QLabel("ID Usuario:", self)
        self.lbl_id.move(25, 280)
        self.txt_id = QLineEdit(self)
        self.txt_id.move(150, 280)

        self.lbl_nom = QLabel("Nombre:", self)
        self.lbl_nom.move(25, 310)
        self.txt_nom = QLineEdit(self)
        self.txt_nom.move(150, 310)

        self.lbl_pwd = QLabel("Contraseña:", self)
        self.lbl_pwd.move(25, 340)
        self.txt_pwd = QLineEdit(self)
        self.txt_pwd.move(150, 340)

        self.lbl_rol = QLabel("Rol (1=Admin, 2=Vendedor):", self)
        self.lbl_rol.move(25, 370)
        self.txt_rol = QLineEdit(self)
        self.txt_rol.move(250, 370)

        # ================= BOTONES =================
        self.btn_add = QPushButton("Agregar", self)
        self.btn_add.move(420, 280)
        self.btn_add.clicked.connect(self.agregar_usuario)

        self.btn_mod = QPushButton("Modificar", self)
        self.btn_mod.move(420, 320)
        self.btn_mod.clicked.connect(self.modificar_usuario)

        self.btn_del = QPushButton("Eliminar", self)
        self.btn_del.move(420, 360)
        self.btn_del.clicked.connect(self.eliminar_usuario)

        self.tabla.cellClicked.connect(self.cargar_seleccion)
        self.cargar_usuarios()

    # ================= TABLA =================
    def cargar_usuarios(self):
        datos = Queries.obtener_usuarios()
        self.tabla.setRowCount(len(datos))
        for i, fila in enumerate(datos):
            for j, val in enumerate(fila):
                self.tabla.setItem(i, j, QTableWidgetItem(str(val)))

    # ================= CRUD =================
    def agregar_usuario(self):
        idu = self.txt_id.text().strip()
        nombre = self.txt_nom.text().strip()
        pwd = self.txt_pwd.text().strip()

        try:
            rol = int(self.txt_rol.text())
        except:
            QMessageBox.warning(self, "Error", "Rol debe ser numérico")
            return

        if not idu or not nombre or not pwd:
            QMessageBox.warning(self, "Error", "Todos los campos son obligatorios")
            return

        try:
            Queries.agregar_usuario(idu, nombre, pwd, rol)
            QMessageBox.information(self, "OK", "Usuario agregado")
            self.cargar_usuarios()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo agregar: {e}")

    def modificar_usuario(self):
        idu = self.txt_id.text().strip()
        nombre = self.txt_nom.text().strip()
        pwd = self.txt_pwd.text().strip()

        try:
            rol = int(self.txt_rol.text())
        except:
            QMessageBox.warning(self, "Error", "Rol debe ser numérico")
            return

        if not idu:
            QMessageBox.warning(self, "Error", "Seleccione un usuario")
            return

        try:
            Queries.modificar_usuario(idu, nombre, pwd, rol)
            QMessageBox.information(self, "OK", "Usuario modificado")
            self.cargar_usuarios()
            self.limpiar_inputs()
        except Exception as e:
            QMessageBox.critical(self, "Error", f"No se pudo modificar: {e}")

    def eliminar_usuario(self):
        fila = self.tabla.currentRow()
        if fila < 0:
            QMessageBox.warning(self, "Error", "Seleccione una fila")
            return

        idu = self.tabla.item(fila, 0).text()

        resp = QMessageBox.question(
            self, "Confirmar",
            f"¿Eliminar usuario {idu}?",
            QMessageBox.Yes | QMessageBox.No
        )

        if resp == QMessageBox.Yes:
            try:
                Queries.eliminar_usuario(idu)
                QMessageBox.information(self, "OK", "Usuario eliminado")
                self.cargar_usuarios()
                self.limpiar_inputs()
            except Exception as e:
                QMessageBox.critical(self, "Error", f"No se pudo eliminar: {e}")

    def cargar_seleccion(self, row, col):
        self.txt_id.setText(self.tabla.item(row, 0).text())
        self.txt_nom.setText(self.tabla.item(row, 1).text())
        self.txt_rol.setText(self.tabla.item(row, 2).text())
        self.txt_pwd.clear()

    def limpiar_inputs(self):
        self.txt_id.clear()
        self.txt_nom.clear()
        self.txt_pwd.clear()
        self.txt_rol.clear()
