from sqlalchemy import Integer,String,Column,Enum,ForeignKey,DateTime
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Ticket(Base):
    __tablename__ = "tickets"

    id = Column(Integer,
    primary_key=True)

    title = Column(String(150))

    description = Column(String(1000),
    nullable=False)

    status = Column(Enum("open","in_progress","resolved"),
    default="open")

    category = Column(Enum("hardware","software","network","other"))

    user_id = Column(Integer,
    ForeignKey("users.id"))

    created_at = Column(DateTime,
    default=datetime.utcnow)
    
    # ناقص هيك شي
    updated_at = Column(DateTime, onupdate=datetime.utcnow)
    # ناقص هيك شي
    user = relationship("User", back_populates="tickets")
    messages = relationship("Message", back_populates="ticket")
    ai_suggestions = relationship("Ai_suggestions", back_populates="ticket")

