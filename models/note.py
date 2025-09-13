# models/note.py
from sqlalchemy import Column, BigInteger, String, DateTime
from models.database import Base
from datetime import datetime


class Note(Base):
    __tablename__ = "note"
    id = Column(BigInteger, primary_key=True)
    title = Column(String)
    content = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)
