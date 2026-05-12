from app.repositories.ticket_repo import create_ticket as create_ticket_repo , get_ticket_by_id as get_ticket_by_id_repo
from app.repositories.ticket_repo import get_all_ticket as get_all_ticket_repo , get_user_ticket , update_ticket as update_ticket_repo
from app.schemas.ticket import Create_ticket
from app.models.Ticket import Ticket
from app.schemas.ticket import Update_ticket
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException
from app.services.ai_service import generate_suggestion
from app.repositories.suggestion_repo import create_ai_suggestion

async def create_ticket(
    user_id :int,
    new_ticket : Create_ticket,
    db:AsyncSession 
):
    ticket =  await create_ticket_repo(new_ticket,user_id,db)
    ai_response = await generate_suggestion(ticket.title,ticket.description)
    await create_ai_suggestion(ticket.id,ai_response,db)
    return ticket

async def get_ticket_by_id(
    ticket_id:int,
    db:AsyncSession
):
    ticket = await get_ticket_by_id_repo(ticket_id,db)
    if ticket :
        return ticket
    raise HTTPException(
        status_code=404,
        detail="Ticket not found"
    )

async def get_all_ticket(
    db:AsyncSession
):
    return await get_all_ticket_repo(db)

async def get_mine(
    user_id:int,
    db : AsyncSession
):
    return await get_user_ticket(user_id,db)

async def update_ticket(
    ticket:Ticket,
    update_ticket:Update_ticket,
    db:AsyncSession
):
    return await update_ticket_repo(ticket,update_ticket,db)
