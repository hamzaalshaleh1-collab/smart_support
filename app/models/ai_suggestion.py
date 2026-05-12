from sqlalchemy import Column,Integer,String,DateTime,ForeignKey,Enum
from sqlalchemy.orm import relationship
from datetime import datetime
from app.database import Base

class Ai_suggestions(Base):
    __tablename__ = "ai_suggestion"

    id = Column(Integer,
    primary_key=True)

    ticket_id = Column(Integer,
    ForeignKey("tickets.id"))

    content = Column(String(1000))

    status = Column(Enum("pending","approved","edited","rejected"))

    final_content = Column(String(1000))

    reviewed_by = Column(Integer,
    ForeignKey("users.id"))

    created_at = Column(DateTime,
    default=datetime.utcnow)

    ticket = relationship("Ticket",
    back_populates="ai_suggestions")

    reviewer = relationship("User",
    back_populates="reviewed_suggestions")