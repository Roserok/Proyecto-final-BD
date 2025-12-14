import sys
from PyQt5.QtWidgets import QApplication
from controllers.login_controller import LoginWindow

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # ----------- ESTILO GLOBAL PARA TODAS LAS VENTANAS -----------
    style = """
    QWidget {
        background-color: #1e1e1e;
        color: white;
        font-family: Segoe UI;
        font-size: 14px;
    }

    /* ----- BOTONES ----- */
    QPushButton {
        background-color: #2979ff;
        color: white;
        padding: 6px;
        border-radius: 6px;
    }
    QPushButton:hover {
        background-color: #5393ff;
    }
    QPushButton:pressed {
        background-color: #1c54b2;
    }

    /* ----- INPUTS ----- */
    QLineEdit {
        background-color: #2c2c2c;
        color: white;
        border: 1px solid #444;
        border-radius: 5px;
        padding: 4px;
    }
    QLineEdit:focus {
        border: 1px solid #2979ff;
    }

    /* ----- LABELS ----- */
    QLabel {
        color: #e0e0e0;
    }

    /* ----- TABLAS ----- */
    QTableWidget {
        background-color: #2b2b2b;
        color: #e0e0e0;
        gridline-color: #444;
        selection-background-color: #2979ff;
        selection-color: white;
    }

    QHeaderView::section {
        background-color: #333;
        color: #e0e0e0;
        padding-left: 2px;
        padding-right: 2px;
        padding-top: 0px;
        padding-bottom: 0px;
        border: none;
        border-bottom: 1px solid #444;
    }
    """

    app.setStyleSheet(style)
    # --------------------------------------------------------------

    ventana = LoginWindow()
    ventana.show()
    sys.exit(app.exec_())
