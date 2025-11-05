from PyQt6.QtWidgets import (
    QApplication, QWidget, QPushButton, QHBoxLayout, QVBoxLayout,
    QGridLayout, QFormLayout, QStackedLayout, QLabel, QLineEdit, QTextEdit
)
from PyQt6.QtCore import Qt
import sys

class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("PyQT6 Layout Example")
        self.resize(800, 600)

        main_layout = QVBoxLayout(self)

        header = QHBoxLayout()
        colors = ["rgb(255, 100, 100)","rgb(100, 255, 100)","rgb(100, 100, 255)"]

        for color in colors:
            label = QLabel()
            label.setStyleSheet(f"background-color: {color}; border-radius: 8px")
            label.setFixedHeight(60);
            header.addWidget(label)

        main_layout.addLayout(header)

        nav_layout = QVBoxLayout()
        self.btn_grid = QPushButton("Grid page")
        self.btn_form = QPushButton("Form page")
        self.btn_mixed = QPushButton("Mixed page")

        for btn in (self.btn_grid, self.btn_form, self.btn_mixed):
            btn.setStyleSheet("padding: 8px; font-weight: bold;")
            nav_layout.addWidget(btn)

        main_layout.addLayout(nav_layout)

        self.stack = QStackedLayout()

        grid_page = QWidget()
        grid_layout = QGridLayout(grid_page)
        for i in range(3):
            for j in range(3):
                grid_layout.addWidget(QLabel(f"({i},{j})", alignment=Qt.AlignmentFlag.AlignCenter), i, j)

        form_page = QWidget()
        form_layout = QFormLayout(form_page)
        form_layout.addRow("Name: ", QLineEdit())
        form_layout.addRow("Email: ", QLineEdit())
        form_layout.addRow("Commentary: ", QLineEdit())

        mixed_page = QWidget()
        mixed_vbox = QVBoxLayout(mixed_page)

        top_hbox = QHBoxLayout()
        top_hbox.addWidget(QPushButton("Left button"))
        top_hbox.addStretch()
        top_hbox.addWidget(QPushButton("Right button"))

        bottom_hbox = QHBoxLayout()
        bottom_hbox.addWidget(QPushButton("Contents left"))
        bottom_hbox.addStretch()
        bottom_hbox.addWidget(QPushButton("Contents right"))

        mixed_vbox.addLayout(top_hbox)
        mixed_vbox.addStretch()
        mixed_vbox.addLayout(bottom_hbox)

        self.stack.addWidget(grid_page)
        self.stack.addWidget(form_page)
        self.stack.addWidget(mixed_page)

        main_layout.addLayout(self.stack)

        self.btn_grid.clicked.connect(lambda: self.stack.setCurrentIndex(0))
        self.btn_form.clicked.connect(lambda: self.stack.setCurrentIndex(1))
        self.btn_mixed.clicked.connect(lambda: self.stack.setCurrentIndex(2))

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec())
