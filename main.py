from gui.main_window import run_app, MainWindow
from PySide6.QtWidgets import QApplication
from PySide6.QtGui import QPalette, QColor
from PySide6.QtCore import Qt
import sys

def enable_dark_mode(app: QApplication):
    app.setStyle("Fusion")

    dark_palette = QPalette()

    dark_color = QColor(45, 45, 45)
    nearly_black = QColor(30, 30, 30)
    highlight = QColor(120,120,120)

    dark_palette.setColor(QPalette.Window, nearly_black)
    dark_palette.setColor(QPalette.WindowText, Qt.white)
    dark_palette.setColor(QPalette.Base, dark_color)
    dark_palette.setColor(QPalette.AlternateBase, nearly_black)
    dark_palette.setColor(QPalette.ToolTipBase, Qt.white)
    dark_palette.setColor(QPalette.ToolTipText, Qt.white)
    dark_palette.setColor(QPalette.Text, Qt.white)
    dark_palette.setColor(QPalette.Button, dark_color)
    dark_palette.setColor(QPalette.ButtonText, Qt.white)
    dark_palette.setColor(QPalette.BrightText, Qt.red)
    dark_palette.setColor(QPalette.Highlight, highlight)
    dark_palette.setColor(QPalette.HighlightedText, Qt.black)

    app.setPalette(dark_palette)

if __name__ == "__main__":
    # run_app()
    app = QApplication(sys.argv)
    enable_dark_mode(app)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())

