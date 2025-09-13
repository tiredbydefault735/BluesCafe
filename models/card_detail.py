# models/card_detail.py
from sqlalchemy import Column, BigInteger, String, ForeignKey
from models.database import Base

class CardDetailView(Base):
    __tablename__ = "card_detail_view"
    id = Column(BigInteger, primary_key=True)
    description = Column(String)
    image = Column(String)  # Pfad zum Bild
    card_id = Column(BigInteger, ForeignKey("card.id"))
