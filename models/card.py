# models/card.py
from sqlalchemy import Column, BigInteger, String, Date, Boolean, ForeignKey
from models.database import Base

class Card(Base):
    __tablename__ = "card"
    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    platform = Column(String)
    start_date = Column(Date, nullable=True)
    end_date = Column(Date, nullable=True)
    type = Column(String)
    is_completed = Column(Boolean, default=False)
    column_id = Column(BigInteger, ForeignKey("columnn.id"))
