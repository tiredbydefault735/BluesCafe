from PyQt5.QtWidgets import (
    QDialog,
    QLabel,
    QTextEdit,
    QPushButton,
    QFileDialog,
    QVBoxLayout,
    QMessageBox,
    QComboBox,
)
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QSystemTrayIcon
from models.database import Session
from models.card_detail import CardDetailView
from models.card import Card
from models.column import Columnn
import os


class DetailView(QDialog):
    def __init__(self, card_data):
        super().__init__()
        self.setWindowTitle("Detailansicht")
        self.card_data = card_data
        self.session = Session()

        layout = QVBoxLayout()
        layout.addWidget(QLabel(f"Name: {card_data.name}"))

        # Plattform Dropdown
        self.platform_dropdown = QComboBox()
        self.platform_dropdown.addItems(["Discord", "Twitter", "Instagram", "Telegram"])
        self.platform_dropdown.setCurrentText(card_data.platform)
        layout.addWidget(QLabel("Plattform:"))
        layout.addWidget(self.platform_dropdown)

        # Typ Dropdown
        self.type_dropdown = QComboBox()
        self.type_dropdown.addItems(["Headshot", "Bust", "Fullbody"])
        self.type_dropdown.setCurrentText(card_data.type)
        layout.addWidget(QLabel("Typ:"))
        layout.addWidget(self.type_dropdown)

        # Spalten Dropdown
        columns = self.session.query(Columnn).all()
        self.column_map = {col.name: col.id for col in columns}
        self.status_dropdown = QComboBox()
        self.status_dropdown.addItems(self.column_map.keys())
        current_column = self.session.query(Columnn).get(card_data.column_id)
        self.status_dropdown.setCurrentText(current_column.name)
        layout.addWidget(QLabel("Status:"))
        layout.addWidget(self.status_dropdown)

        # Beschreibung
        self.description = QTextEdit()
        layout.addWidget(QLabel("Beschreibung:"))
        layout.addWidget(self.description)

        # Bild-Upload
        self.upload_btn = QPushButton("Bild hochladen")
        self.upload_btn.clicked.connect(self.upload_image)
        layout.addWidget(self.upload_btn)

        # Speichern
        self.save_btn = QPushButton("Speichern")
        self.save_btn.clicked.connect(self.save_data)
        layout.addWidget(self.save_btn)

        self.setLayout(layout)
        self.load_existing_data()

    def load_existing_data(self):
        detail = (
            self.session.query(CardDetailView)
            .filter_by(card_id=self.card_data.id)
            .first()
        )
        if detail:
            self.description.setText(detail.description or "")
            self.image_path = detail.image or ""
        else:
            self.image_path = ""

    def upload_image(self):
        path, _ = QFileDialog.getOpenFileName(
            self, "Bild auswählen", "", "Images (*.png *.jpg *.jpeg)"
        )
        if path:
            self.image_path = path
            QMessageBox.information(
                self, "Bild", f"Bild ausgewählt:\n{os.path.basename(path)}"
            )

    def save_data(self):
        detail = (
            self.session.query(CardDetailView)
            .filter_by(card_id=self.card_data.id)
            .first()
        )
        if not detail:
            detail = CardDetailView(card_id=self.card_data.id)

        detail.description = self.description.toPlainText()
        detail.image = self.image_path
        self.session.add(detail)

        card = self.session.query(Card).get(self.card_data.id)
        card.platform = self.platform_dropdown.currentText()
        card.type = self.type_dropdown.currentText()

        new_column_name = self.status_dropdown.currentText()
        new_column_id = self.column_map[new_column_name]
        card.column_id = new_column_id

        self.session.commit()

        # Statuswechsel-Benachrichtigung
        if new_column_name == "Complete":
            self.notify(f"✅ {card.name} wurde als abgeschlossen markiert.")
        elif new_column_name == "Cancelled":
            self.notify(f"❌ {card.name} wurde abgebrochen.")

        QMessageBox.information(self, "Gespeichert", "Daten wurden gespeichert.")
        self.close()

    def notify(self, message):
        tray = QSystemTrayIcon(QIcon("assets/icon.png"))
        tray.show()
        tray.showMessage(
            "Commission Tracker", message, QSystemTrayIcon.Information, 3000
        )
