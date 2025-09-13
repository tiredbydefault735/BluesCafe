from PyQt5.QtWidgets import QWidget, QVBoxLayout, QLabel, QProgressBar
from models.database import Session
from models.card import Card
from models.column import Columnn
from datetime import datetime


class StatisticsPage(QWidget):
    def __init__(self):
        super().__init__()
        self.session = Session()
        layout = QVBoxLayout()
        layout.addWidget(QLabel("📊 Statistiken"))

        total = self.session.query(Card).count()
        layout.addWidget(QLabel(f"🔢 Gesamtanzahl: {total}"))

        # Statusverteilung
        columns = self.session.query(Columnn).all()
        for col in columns:
            count = self.session.query(Card).filter(Card.column_id == col.id).count()
            layout.addWidget(QLabel(f"{col.name}: {count}"))

        # Fortschritt
        completed_id = next((c.id for c in columns if c.name == "Complete"), None)
        completed = (
            self.session.query(Card).filter(Card.column_id == completed_id).count()
        )
        progress = int((completed / total) * 100) if total > 0 else 0

        layout.addWidget(QLabel(f"✅ Fortschritt: {progress}% abgeschlossen"))
        bar = QProgressBar()
        bar.setValue(progress)
        layout.addWidget(bar)

        # Durchschnittsdauer
        durations = []
        cards = (
            self.session.query(Card)
            .filter(Card.start_date != None, Card.end_date != None)
            .all()
        )
        for card in cards:
            delta = (card.end_date - card.start_date).days
            if delta >= 0:
                durations.append(delta)

        if durations:
            avg = sum(durations) / len(durations)
            layout.addWidget(QLabel(f"📅 Durchschnittliche Dauer: {avg:.1f} Tage"))
        else:
            layout.addWidget(QLabel("📅 Keine abgeschlossenen Zeiträume verfügbar"))

        self.setLayout(layout)
