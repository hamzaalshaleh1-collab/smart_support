from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer,
    primary_key=True)

    ticket_id = Column(Integer,
    ForeignKey("tickets.id"))

    sender_id = Column(Integer,
    ForeignKey("users.id"))

    content = Column(String(1000),
    nullable=False)

    type = Column(Enum("user_message","ai_suggestion","admin_reply"))

    created_at = Column(DateTime,
    default=datetime.utcnow)

    user = relationship("User",
    back_populates="messages")

    ticket = relationship("Ticket",
    back_populates="messages")

