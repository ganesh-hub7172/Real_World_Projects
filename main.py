import sys
from PyQt5.QtWidgets import (
    QApplication, QWidget, QLabel, QVBoxLayout
)
from PyQt5.QtCore import QTimer, QTime, Qt
from PyQt5.QtGui import QFont


class DigitalDashboard(QWidget):
    def __init__(self):
        super().__init__()

        # Window settings
        self.setWindowTitle("Digital Dashboard for Daily Routine")
        self.setGeometry(100, 100, 600, 400)
        self.setStyleSheet("background-color: #333; color: white;")

        # Layout
        layout = QVBoxLayout()

        # Clock label
        self.clock = QLabel()
        self.clock.setFont(QFont("Arial", 30))
        self.clock.setStyleSheet("color: #00ffcc;")
        self.clock.setAlignment(Qt.AlignCenter)

        layout.addWidget(self.clock)
        self.setLayout(layout)

        # Timer
        timer = QTimer(self)
        timer.timeout.connect(self.update_time)
        timer.start(1000)

        self.update_time()

    def update_time(self):
        current_time = QTime.currentTime().toString("HH:mm:ss")
        self.clock.setText(current_time)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = DigitalDashboard()
    window.show()
    sys.exit(app.exec_())