from app.schemas.user import Create_user,User_login
from app.core.security import hash_password , verify_password , create_access_token
from app.repositories.user_repo import create_user , get_user_by_email
from fastapi import HTTPException
from sqlalchemy.ext.asyncio import AsyncSession


async def register(
    new_user:Create_user,
    db:AsyncSession

):
    user = await get_user_by_email(new_user.email,db)

    if user:
        raise HTTPException(
            status_code=400,
            detail="Email Already Exists"
        )
    new_user.password = hash_password(new_user.password)
    return await create_user(new_user,db)

async def login(
    user_login:User_login,
    db:AsyncSession
):
    user = await get_user_by_email(user_login.email,db)

    if user:
        if verify_password(user_login.password,user.hashed_password):
            token = create_access_token({"id":user.id})
            return {"access_token":token,
                    "token_type":"bearer"}
        raise HTTPException(status_code=400,detail="password is incorrect")
    raise HTTPException(
        status_code=400,
        detail="The email not found"
    )
    

