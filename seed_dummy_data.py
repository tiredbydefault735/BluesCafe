from models.database import Session, Base, engine
from models.column import Columnn
from models.card import Card
from models.card_detail import CardDetailView
from datetime import date

Base.metadata.create_all(engine)
session = Session()

# Spalten-Daten
columns = [
    {
        "name": "Not started",
        "img": "assets/column_images/not_started.png",
        "description": "Noch nicht begonnen",
    },
    {
        "name": "Sketch",
        "img": "assets/column_images/sketch.png",
        "description": "Skizzenphase",
    },
    {
        "name": "Lining",
        "img": "assets/column_images/lining.png",
        "description": "Linienzeichnung",
    },
    {
        "name": "Coloring",
        "img": "assets/column_images/coloring.png",
        "description": "Farbgebung",
    },
    {
        "name": "Shading",
        "img": "assets/column_images/shading.png",
        "description": "Schattierung",
    },
    {
        "name": "Complete",
        "img": "assets/column_images/complete.png",
        "description": "Abgeschlossen",
    },
    {
        "name": "Cancelled",
        "img": "assets/column_images/cancelled.png",
        "description": "Abgebrochen",
    },
]

# Einfügen der Spalten
column_objs = []
for idx, col in enumerate(columns):
    c = Columnn(
        id=idx + 1, name=col["name"], img=col["img"], description=col["description"]
    )
    session.add(c)
    column_objs.append(c)

session.commit()

# Beispielkarten
cards = [
    {
        "name": "Alice",
        "platform": "Discord",
        "start_date": date(2025, 9, 10),
        "end_date": None,
        "type": "Headshot",
        "is_completed": False,
        "column_id": column_objs[0].id,
    },
    {
        "name": "Bob",
        "platform": "Twitter",
        "start_date": date(2025, 9, 5),
        "end_date": date(2025, 9, 12),
        "type": "Bust",
        "is_completed": True,
        "column_id": column_objs[5].id,
    },
    {
        "name": "Charlie",
        "platform": "Instagram",
        "start_date": None,
        "end_date": None,
        "type": "Fullbody",
        "is_completed": False,
        "column_id": column_objs[2].id,
    },
]

# Karten + Detailansicht einfügen
for idx, card in enumerate(cards):
    c = Card(id=idx + 1, **card)
    session.add(c)
    detail = CardDetailView(
        id=idx + 1, description=f"Detailbeschreibung für {card['name']}", image=""
    )
    detail.card_id = c.id
    session.add(detail)

session.commit()
print("Dummy-Daten erfolgreich eingefügt.")
