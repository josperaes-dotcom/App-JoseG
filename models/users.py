from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from core.database import Base

class User(Base):

    __tablename__ = "usuarios"

    id = Column(Integer, primary_key=True, autoincrement=True)
    email = Column(String(100), nullable=False)
    username = Column(String(15), nullable=False)
    password = Column(String(100), nullable=False)
    role = Column(String(30), default="aprendiz")
    created_at = Column(DateTime, default=datetime.now)