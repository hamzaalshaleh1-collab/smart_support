from pydantic import BaseModel
from datetime import datetime

class Create_message(BaseModel):
    content:str

class Out_message(BaseModel):
    id:int
    type:str
    content:str
    created_at:datetime
    ticket_id:int
    sender_id:int
    class Config:
        from_attributes = True

