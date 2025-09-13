# models/column.py
from sqlalchemy import Column, BigInteger, String
from models.database import Base

class Columnn(Base):
    __tablename__ = "columnn"
    id = Column(BigInteger, primary_key=True)
    name = Column(String)
    img = Column(String)
    description = Column(String)
