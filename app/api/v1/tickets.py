from fastapi import APIRouter,Depends
from app.core.dependencies import get_db,get_current_user,get_admin_user
from app.schemas.ticket import Create_ticket
from sqlalchemy.ext.asyncio import AsyncSession
from app.services.ticket_service import create_ticket , get_all_ticket as  get_all_ticket_service, get_mine as get_mine_servier,get_ticket_by_id as get_ticket_by_id_service
from app.schemas.ticket import Update_ticket
from app.services.ticket_service import update_ticket as update_ticket_service

router = APIRouter(
    prefix="/ticket",
    tags=["tickets"]
)

@router.post("/create")
async def create(
    data:Create_ticket,
    db:AsyncSession = Depends(get_db),
    current_user = Depends(get_current_user)
):
    return await create_ticket(
        user_id=current_user.id,
        new_ticket=data,
        db=db
    )

@router.get("/all")
async def get_all_ticket(
    db:AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)

):
    return await get_all_ticket_service(db=db)

@router.get('/mine')
async def get_mine(
    db:AsyncSession = Depends(get_db),
    current_user  = Depends(get_current_user),

):
    return await get_mine_servier(
        user_id=current_user.id,
        db = db
    )

@router.get('/get_by_id/{id}')
async def get_ticket_by_id(
    id : int,
    db:AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)
):    
    return await get_ticket_by_id_service(
    ticket_id=id,
    db=db
    )



@router.patch("/update/{id}")
async def update_ticket(
    id: int,
    data: Update_ticket,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)
):
    ticket = await get_ticket_by_id_service(id, db)
    return await update_ticket_service(ticket, data, db)
