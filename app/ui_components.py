from PyQt6.QtWidgets import QPushButton, QLabel, QTableWidget
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

BUTTON_STYLE = """
    QPushButton {
        background-color: #2196F3;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px;
    }
    QPushButton:hover {
        background-color: #1E88E5;
    }
    QPushButton:pressed {
        background-color: #1565C0;
    }
"""

IMAGE_CONTAINER_STYLE = """
    QLabel {
        border: 2px dashed #BDBDBD;
        border-radius: 10px;
        background-color: #FAFAFA;
        color: #757575;
    }
"""

TABLE_STYLE = """
    QTableWidget {
        background-color: #FFFFFF;
        border: 1px solid #E0E0E0;
        border-radius: 6px;
        gridline-color: #F5F5F5;
    }
    QHeaderView::section {
        background-color: #F5F5F5;
        padding: 6px;
        border: none;
        border-bottom: 2px solid #E0E0E0;
        font-weight: bold;
    }
"""

class StyledButton(QPushButton):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(BUTTON_STYLE)
        self.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        self.setFixedHeight(45)
        self.setCursor(Qt.CursorShape.PointingHandCursor)

class ImageContainer(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setStyleSheet(IMAGE_CONTAINER_STYLE)
        self.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.setFixedSize(480, 340)

class StatusLabel(QLabel):
    def __init__(self, text, parent=None):
        super().__init__(text, parent)
        self.setFont(QFont("Segoe UI", 15, QFont.Weight.Bold))
        self.setStyleSheet("color: #424242; margin-top: 10px;")

class StyledTable(QTableWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.setStyleSheet(TABLE_STYLE)
        self.setFont(QFont("Segoe UI", 10))
