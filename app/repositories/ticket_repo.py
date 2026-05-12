from app.models.Ticket import Ticket
from app.schemas.ticket import Create_ticket,Update_ticket
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

async def create_ticket(
    add_ticket : Create_ticket,
    user_id:int,
    db : AsyncSession
):
    new_ticket = Ticket(
        user_id = user_id,
        title = add_ticket.title,
        description = add_ticket.description
    )

    db.add(new_ticket)

    await db.commit()
    await db.refresh(new_ticket)
    
    return new_ticket

async def get_ticket_by_id(
    id:int,
    db:AsyncSession
):
    result = await db.execute(select(Ticket).where(Ticket.id == id))
    ticket = result.scalar_one_or_none()

    return ticket

async def get_all_ticket(
    db:AsyncSession
):
    result = await db.execute(select(Ticket))
    tickets =  result.scalars().all()

    return tickets

async def get_user_ticket(
    user_id:int,
    db:AsyncSession
):
    result = await db.execute(select(Ticket).where(Ticket.user_id == user_id))
    tickets =  result.scalars().all()

    return tickets

async def update_ticket(
    ticket:Ticket,
    data:Update_ticket,
    db:AsyncSession
):
    if data.status is not None:
        ticket.status = data.status
    if data.category is not None:
        ticket.category = data.category
    
    await db.commit()
    await db.refresh(ticket)
    return ticket
    

