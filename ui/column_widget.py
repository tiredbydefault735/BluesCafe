from PyQt5.QtWidgets import QWidget, QLabel, QVBoxLayout, QListWidget, QListWidgetItem
from PyQt5.QtGui import QPixmap
from PyQt5.QtCore import Qt
from models.database import Session
from models.card import Card
from ui.card_widget import CardWidget


class ColumnWidget(QWidget):
    def __init__(self, column_data):
        super().__init__()
        self.column_data = column_data
        layout = QVBoxLayout()

        # Bild anzeigen
        image = QLabel()
        image.setPixmap(QPixmap(column_data.img).scaledToWidth(200))
        layout.addWidget(image)

        # Titel
        title = QLabel(column_data.name)
        layout.addWidget(title)

        # Beschreibung
        desc = QLabel(column_data.description)
        layout.addWidget(desc)

        # Kartenliste mit Drag & Drop
        self.card_list = QListWidget()
        self.card_list.setAcceptDrops(True)
        self.card_list.setDragEnabled(True)
        self.card_list.setDefaultDropAction(Qt.MoveAction)
        self.card_list.column_id = column_data.id  # custom Attribut
        layout.addWidget(self.card_list)

        self.setLayout(layout)

        # Events überschreiben
        self.card_list.dragEnterEvent = self.dragEnterEvent
        self.card_list.dragMoveEvent = self.dragMoveEvent
        self.card_list.dropEvent = self.dropEvent

    def add_card(self, card_data):
        item = QListWidgetItem()
        widget = CardWidget(card_data)
        item.setSizeHint(widget.sizeHint())
        self.card_list.addItem(item)
        self.card_list.setItemWidget(item, widget)

    def dragEnterEvent(self, event):
        event.accept()

    def dragMoveEvent(self, event):
        event.accept()

    def dropEvent(self, event):
        item = event.source().currentItem()
        widget = event.source().itemWidget(item)
        card_data = widget.card_data

        # Entferne aus alter Liste
        event.source().takeItem(event.source().row(item))

        # Neue Karte erzeugen
        new_item = QListWidgetItem()
        new_widget = CardWidget(card_data)
        new_item.setSizeHint(new_widget.sizeHint())
        self.card_list.addItem(new_item)
        self.card_list.setItemWidget(new_item, new_widget)

        # DB aktualisieren
        session = Session()
        card = session.query(Card).get(card_data.id)
        card.column_id = self.card_list.column_id
        session.commit()
