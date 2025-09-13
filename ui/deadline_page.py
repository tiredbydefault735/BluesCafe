from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QListWidget, QListWidgetItem
from PyQt5.QtGui import QIcon
from PyQt5.QtWidgets import QSystemTrayIcon
from datetime import datetime, timedelta
from models.database import Session
from models.card import Card
from ui.card_widget import CardWidget


class DeadlinePage(QWidget):
    def __init__(self, tray_icon):
        super().__init__()
        self.tray = tray_icon
        layout = QVBoxLayout()
        layout.addWidget(QLabel("⏰ Deadlines in den nächsten 14 Tagen"))

        self.card_list = QListWidget()
        layout.addWidget(self.card_list)
        self.setLayout(layout)

        self.load_deadlines()

    def load_deadlines(self):
        session = Session()
        today = datetime.today().date()
        deadline_limit = today + timedelta(days=14)

        cards = (
            session.query(Card)
            .filter(Card.end_date != None, Card.end_date <= deadline_limit)
            .order_by(Card.end_date)
            .all()
        )

        for card in cards:
            item = QListWidgetItem()
            widget = CardWidget(card)
            item.setSizeHint(widget.sizeHint())
            self.card_list.addItem(item)
            self.card_list.setItemWidget(item, widget)

            days_left = (card.end_date - today).days
            if days_left <= 3:
                self.notify(
                    f"⚠️ {card.name} muss bis {card.end_date.strftime('%d.%m.%Y')} abgeschlossen sein!"
                )

    def notify(self, message):
        self.tray.showMessage(
            "Commission Tracker", message, QSystemTrayIcon.Warning, 4000
        )
