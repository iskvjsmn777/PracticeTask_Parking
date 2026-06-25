import sys
import os
import datetime
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout, QHBoxLayout,
    QPushButton, QLabel, QFileDialog, QTableWidget, QTableWidgetItem, QHeaderView
)
from PyQt6.QtGui import QPixmap, QFont
from PyQt6.QtCore import Qt

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from app.predictor import ParkingPredictor

class ParkingApp(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Интеллектуальная система контроля парковки")
        self.resize(1050, 650)
        self.predictor = ParkingPredictor()
        self.total_processed = 0
        self.free_count = 0
        self.occupied_count = 0
        self.init_ui()

    def init_ui(self):
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QHBoxLayout(main_widget)
        left_widget = QWidget()
        left_layout = QVBoxLayout(left_widget)
        self.btn_upload = QPushButton("📥 Загрузить снимок парковочного места")
        self.btn_upload.setFont(QFont("Arial", 11, QFont.Weight.Bold))
        self.btn_upload.setFixedHeight(45)
        self.btn_upload.clicked.connect(self.process_image)
        left_layout.addWidget(self.btn_upload)
        self.lbl_image = QLabel("Место для изображения\n(Перетащите или загрузите файл)")
        self.lbl_image.setStyleSheet("border: 3px dashed #bcbcbc; background-color: #f7f7f7; color: #777;")
        self.lbl_image.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.lbl_image.setFixedSize(450, 320)
        left_layout.addWidget(self.lbl_image)
        self.lbl_status = QLabel("Статус места: Ожидание")
        self.lbl_status.setFont(QFont("Arial", 15, QFont.Weight.Bold))
        left_layout.addWidget(self.lbl_status)
        self.lbl_conf = QLabel("Уверенность ИИ: —")
        self.lbl_conf.setFont(QFont("Arial", 12))
        left_layout.addWidget(self.lbl_conf)
        left_layout.addStretch()
        main_layout.addWidget(left_widget)
        right_widget = QWidget()
        right_layout = QVBoxLayout(right_widget)
        stats_layout = QHBoxLayout()
        self.lbl_stat_total = QLabel("Обработано: 0")
        self.lbl_stat_free = QLabel("Свободно: 0")
        self.lbl_stat_occ = QLabel("Занято: 0")
        for lbl in [self.lbl_stat_total, self.lbl_stat_free, self.lbl_stat_occ]:
            lbl.setFont(QFont("Arial", 11, QFont.Weight.Bold))
            lbl.setStyleSheet("background-color: #eaeaea; padding: 8px; border-radius: 4px;")
            stats_layout.addWidget(lbl)
        right_layout.addLayout(stats_layout)
        right_layout.addWidget(QLabel("📜 Журнал проверок системы (История):"))
        self.table_history = QTableWidget()
        self.table_history.setColumnCount(3)
        self.table_history.setHorizontalHeaderLabels(["Время запроса", "Результат ИИ", "Точность (Уверенность)"])
        self.table_history.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        right_layout.addWidget(self.table_history)
        main_layout.addWidget(right_widget)

    def process_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Выбрать снимок парковки", "", "Images (*.png *.jpg *.jpeg)")
        if not file_path:
            return
        pixmap = QPixmap(file_path)
        self.lbl_image.setPixmap(pixmap.scaled(self.lbl_image.size(), Qt.AspectRatioMode.KeepAspectRatio,
                                               Qt.TransformationMode.SmoothTransformation))
        status, confidence = self.predictor.predict(file_path)
        if status == "Свободно":
            self.lbl_status.setText("Статус места: СВОБОДНО")
            self.lbl_status.setStyleSheet("color: #2e7d32;")
            self.free_count += 1
        else:
            self.lbl_status.setText("Статус места: ЗАНЯТО")
            self.lbl_status.setStyleSheet("color: #c62828;")
            self.occupied_count += 1
        self.lbl_conf.setText(f"Уверенность ИИ: {confidence:.2f}%")
        self.total_processed += 1
        self.lbl_stat_total.setText(f"Обработано: {self.total_processed}")
        self.lbl_stat_free.setText(f"Свободно: {self.free_count}")
        self.lbl_stat_occ.setText(f"Занято: {self.occupied_count}")
        time_now = datetime.datetime.now().strftime("%H:%M:%S")
        row = self.table_history.rowCount()
        self.table_history.insertRow(row)
        self.table_history.setItem(row, 0, QTableWidgetItem(time_now))
        self.table_history.setItem(row, 1, QTableWidgetItem(status))
        self.table_history.setItem(row, 2, QTableWidgetItem(f"{confidence:.1f}%"))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ParkingApp()
    window.show()
    sys.exit(app.exec())
