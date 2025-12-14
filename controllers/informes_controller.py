from PyQt5.QtWidgets import (
    QWidget, QPushButton, QVBoxLayout, QHBoxLayout,
    QTableWidget, QTableWidgetItem, QLabel, QInputDialog, QMessageBox
)
from PyQt5.QtCore import Qt
from db.queries import Queries


class VentanaInformes(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Informes - Confecciones")
        self.setGeometry(300, 150, 900, 500)

        # ================= LAYOUT PRINCIPAL =================
        layout_principal = QVBoxLayout()

        # ---------------- TITULO ----------------
        titulo = QLabel("📊 INFORMES DEL SISTEMA")
        titulo.setAlignment(Qt.AlignCenter)
        titulo.setStyleSheet("font-size:20px; font-weight:bold;")
        layout_principal.addWidget(titulo)

        # ================= BOTONES =================
        layout_botones = QHBoxLayout()

        col_1 = QVBoxLayout()
        col_2 = QVBoxLayout()
        col_3 = QVBoxLayout()

        # --------- BOTONES ----------
        self.btn1 = QPushButton("Pendientes")
        self.btn2 = QPushButton("Pendientes x Cliente")
        self.btn3 = QPushButton("Stock Real")

        self.btn4 = QPushButton("Colegios")
        self.btn5 = QPushButton("Uniformes x Colegio")
        self.btn7 = QPushButton("Ventas x Colegio")

        self.btn8 = QPushButton("Total Ventas")
        self.btn9 = QPushButton("Clientes Frecuentes")
        self.btn10 = QPushButton("Bajo Stock")

        # --------- COLUMNA 1 ---------
        col_1.addWidget(self.btn1)
        col_1.addWidget(self.btn2)
        col_1.addWidget(self.btn3)

        # --------- COLUMNA 2 ---------
        col_2.addWidget(self.btn4)
        col_2.addWidget(self.btn5)
        col_2.addWidget(self.btn7)

        # --------- COLUMNA 3 ---------
        col_3.addWidget(self.btn8)
        col_3.addWidget(self.btn9)
        col_3.addWidget(self.btn10)

        layout_botones.addLayout(col_1)
        layout_botones.addLayout(col_2)
        layout_botones.addLayout(col_3)

        layout_principal.addLayout(layout_botones)

        # ================= TABLA =================
        self.tabla = QTableWidget()
        layout_principal.addWidget(self.tabla)

        self.setLayout(layout_principal)

        # ================= CONEXIONES =================
        self.btn1.clicked.connect(self.informe_1)
        self.btn2.clicked.connect(self.informe_2)
        self.btn3.clicked.connect(self.informe_3)
        self.btn4.clicked.connect(self.informe_4)
        self.btn5.clicked.connect(self.informe_5)
        self.btn7.clicked.connect(self.informe_7)
        self.btn8.clicked.connect(self.informe_8)
        self.btn9.clicked.connect(self.informe_9)
        self.btn10.clicked.connect(self.informe_10)

    # ====================================================
    def cargar_tabla(self, headers, datos, widths=None):
        self.tabla.clear()
        self.tabla.setRowCount(len(datos))
        self.tabla.setColumnCount(len(headers))
        self.tabla.setHorizontalHeaderLabels(headers)

        for f, fila in enumerate(datos):
            for c, val in enumerate(fila):
                self.tabla.setItem(f, c, QTableWidgetItem(str(val)))

        if widths:
            for i, w in enumerate(widths):
                self.tabla.setColumnWidth(i, w)

    # ================= INFORMES =================
    def informe_1(self):
        self.cargar_tabla(
            ["Pedido", "Fecha", "Producto", "Cantidad"],
            Queries.productos_pendientes(),
            [80, 160, 350, 80]
        )

    def informe_2(self):
        self.cargar_tabla(
            ["Cliente", "Pedido", "Producto", "Cantidad", "Estado"],
            Queries.productos_pendientes_por_cliente(),
            [200, 80, 300, 80, 100]
        )

    def informe_3(self):
        self.cargar_tabla(
            ["Código", "Producto", "Existencia", "Encargados", "Stock Real"],
            Queries.stock_real_productos(),
            [80, 300, 90, 100, 90]
        )

    def informe_4(self):
        self.cargar_tabla(
            ["ID", "Nombre", "Dirección", "Teléfono"],
            Queries.listar_colegios_con_uniformes(),
            [60, 220, 300, 120]
        )

    # ================== INFORME 5 CORREGIDO ==================
    def informe_5(self):
        id_colegio, ok = QInputDialog.getInt(
            self,
            "Uniformes por Colegio",
            "Ingrese el ID del colegio:",
            min=1
        )

        if not ok:
            return

        datos = Queries.obtener_uniforme_de_colegio(id_colegio)

        if not datos:
            QMessageBox.information(
                self,
                "Sin resultados",
                "Este colegio no tiene uniformes registrados."
            )
            return

        self.cargar_tabla(
            ["ID Pieza", "Pieza", "Color", "Tela", "Bordado",
             "Lugar", "Estampado", "Mangas", "Cuello"],
            datos
        )

    def informe_7(self):
        self.cargar_tabla(
            ["ID", "Colegio", "Total Vendido"],
            Queries.total_vendido_por_colegio(),
            [80, 300, 120]
        )

    def informe_8(self):
        self.cargar_tabla(
            ["Total Ventas"],
            Queries.productos_mas_vendidos(),
            [200]
        )

    def informe_9(self):
        self.cargar_tabla(
            ["Documento", "Cliente", "Compras"],
            Queries.clientes_con_mas_compras(),
            [150, 300, 100]
        )

    def informe_10(self):
        self.cargar_tabla(
            ["Código", "Producto", "Stock"],
            Queries.productos_bajo_stock(),
            [80, 350, 80]
        )
