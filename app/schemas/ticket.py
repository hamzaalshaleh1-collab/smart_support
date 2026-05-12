from pydantic import BaseModel
from datetime import datetime

class Create_ticket(BaseModel):
    title:str
    description:str

class Update_ticket(BaseModel):
    status:str | None=None
    category:str | None=None
class Out_ticket(BaseModel):
    id:int
    title:str
    description:str
    category:str
    status:str
    created_at:datetime
    update_at:datetime
    user_id :int
    class Config:
        from_attributes = True