from fastapi import APIRouter, Depends
from app.core.dependencies import get_db, get_admin_user
from app.schemas.ai_suggestion import AiSuggestion_review
from app.services.suggestion_service import get_pending, get_by_ticket, review_suggestion
from sqlalchemy.ext.asyncio import AsyncSession

router = APIRouter(prefix="/suggestions", tags=["suggestions"])


@router.get("/pending")
async def get_pending_suggestions(
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)
):
    return await get_pending(db)

@router.get("/{ticket_id}")
async def get_suggestion(
    ticket_id: int,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)
):
    return await get_by_ticket(ticket_id, db)

# admin يراجع
@router.patch("/{ticket_id}")
async def review(
    ticket_id: int,
    data: AiSuggestion_review,
    db: AsyncSession = Depends(get_db),
    current_user = Depends(get_admin_user)
):
    return await review_suggestion(ticket_id, data, current_user.id, db)