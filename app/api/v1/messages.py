from fastapi import APIRouter,Depends
from app.core.dependencies import get_current_user , get_db
from app.schemas.message import Create_message
from app.repositories.message_repo import create_message as create_message_repo,get_ticket_message
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(
    prefix="/message",
    tags=["messages"]
)

@router.post('/send/{ticket_id}')
async def send_message(
    ticket_id:int,
    data : Create_message,
    db:AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user),
):
    return await create_message_repo(
        create_message=data,
        sender_id=current_user.id,
        ticket_id=ticket_id,
        type="user_message",
        db = db
    )

@router.get('/all/{ticket_id}')
async def get_all_message_by_ticket_id(
    ticket_id:int,
    db:AsyncSession = Depends(get_db)
):
    return await get_ticket_message(
        ticket_id=ticket_id,
        db=db
    )