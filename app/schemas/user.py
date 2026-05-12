from pydantic import BaseModel,EmailStr


class Create_user(BaseModel):
    email:EmailStr
    password:str
    full_name:str
    
class User_login(BaseModel):
    email:EmailStr
    password:str

class User_out(BaseModel):
    id:int
    email:str
    full_name:str
    role:str

    class Config:
        from_attributes = True

class Token(BaseModel):
    access_token : str
    type_token:str = "bearer" 

