import sys
from PySide6.QtWidgets import QApplication, QMainWindow, QPushButton, QLabel, QFileDialog, QVBoxLayout, QWidget
from backend.processor import process_image

class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("MangaSense")

        self.label = QLabel("No image loaded")

        self.button = QPushButton("Open Image")
        self.button.clicked.connect(self.open_image)

        layout = QVBoxLayout()
        layout.addWidget(self.label)
        layout.addWidget(self.button)

        container = QWidget()
        container.setLayout(layout)
        self.setCentralWidget(container)

    def open_image(self):
        file_path, _ = QFileDialog.getOpenFileName(self, "Select Image")

        if file_path:
            result = process_image(file_path)
            self.label.setText(result)

app = QApplication(sys.argv)
window = MainWindow()
window.show()
sys.exit(app.exec())