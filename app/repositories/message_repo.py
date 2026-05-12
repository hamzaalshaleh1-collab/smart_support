from app.models.message import Message
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select
from app.schemas.message import Create_message

async def create_message(
    create_message:Create_message,
    sender_id:int,
    ticket_id:int,
    type : str,
    db:AsyncSession
):
    new_message = Message(
        sender_id = sender_id,
        ticket_id = ticket_id,
        type = type,
        content = create_message.content
    )
    db.add(new_message)
    await db.commit()
    await db.refresh(new_message)

    return new_message

async def get_ticket_message(
        ticket_id:int,
        db:AsyncSession
):
    result = await db.execute(select(Message).where(Message.ticket_id == ticket_id))
    messages =  result.scalars().all()

    return messages


    

