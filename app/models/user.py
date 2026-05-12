from sqlalchemy import Column,Integer,String,Enum,DateTime
from datetime import datetime
from sqlalchemy.orm import relationship 
from app.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(Integer,primary_key=True,
    index=True)

    email = Column(String(150),
    unique=True)

    hashed_password = Column(String(255))

    full_name = Column(String(150))

    role = Column(Enum("user","admin"),
    default="user")

    created_at = Column(DateTime,
    default=datetime.utcnow)

    tickets = relationship("Ticket",
    back_populates="user")

    messages = relationship("Message",
    back_populates="user")

    reviewed_suggestions = relationship("Ai_suggestions",
    back_populates="reviewer")

