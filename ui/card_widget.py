from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QDialog
from PyQt5.QtCore import Qt
from ui.detail_view import DetailView


class CardWidget(QWidget):
    def __init__(self, card_data):
        super().__init__()
        self.card_data = card_data
        self.setStyleSheet("border: 1px solid gray; padding: 5px;")
        self.setAttribute(Qt.WA_StyledBackground, True)

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"👤 {card_data.name}"))
        layout.addWidget(QLabel(f"📱 {card_data.platform}"))
        layout.addWidget(QLabel(f"🎨 {card_data.type}"))
        self.setLayout(layout)

    def mouseDoubleClickEvent(self, event):
        detail = DetailView(self.card_data)
        detail.exec_()
