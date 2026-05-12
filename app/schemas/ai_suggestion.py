from pydantic import BaseModel
from datetime import datetime

class AiSuggestion_out(BaseModel):
    id: int
    ticket_id: int
    content: str        
    status: str
    final_content: str | None = None 
    reviewed_by: int | None = None    
    created_at: datetime

    class Config:
        from_attributes = True

class AiSuggestion_review(BaseModel):
    status: str  
    final_content: str | None = None  