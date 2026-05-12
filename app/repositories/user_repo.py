from app.models.user import User
from sqlalchemy.future import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.schemas.user import Create_user


async def get_user_by_id(
    id:int,
    db:AsyncSession
):
    result = await db.execute(select(User).where(User.id==id))
    user = result.scalar_one_or_none()
    return user

async def get_user_by_email(
    email:str,
    db:AsyncSession
):
    result = await db.execute(select(User).where(User.email==email))
    user = result.scalar_one_or_none()
    return user

async def create_user(
    new_user : Create_user,
    db : AsyncSession
):
    new_user = User(
        email = new_user.email,
        hashed_password = new_user.password,
        full_name = new_user.full_name
    )

    db.add(new_user)

    await db.commit()
    await db.refresh(new_user)

    return new_user
    

