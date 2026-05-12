from fastapi import APIRouter,Depends
from app.core.dependencies import get_db
from app.schemas.user import Create_user,User_login
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.auth_service import register as create_user_register,login as user_login

router = APIRouter(prefix="/auth",tags=["auth"])

@router.post("/register")
async def register(
    new_user:Create_user,
    db:AsyncSession = Depends(get_db)
):
    return await create_user_register(new_user,db)

@router.post('/login')
async def login(
    data:User_login,
    db:AsyncSession = Depends(get_db)
):
    return await user_login(data,db)


    
    

