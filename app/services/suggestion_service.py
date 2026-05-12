from sqlalchemy.ext.asyncio import AsyncSession
from app.repositories.suggestion_repo import get_pending as get_pending_repo,get_by_ticket_id ,update_suggestion
from fastapi import HTTPException
from app.schemas.ai_suggestion import AiSuggestion_review


async def get_pending(db: AsyncSession):
    return await get_pending_repo(db)

async def get_by_ticket(ticket_id: int, db: AsyncSession):
    suggestion = await get_by_ticket_id(ticket_id, db)
    if not suggestion:
        raise HTTPException(status_code=404, detail="Suggestion not found")
    return suggestion

async def review_suggestion(
    ticket_id: int,
    data: AiSuggestion_review,
    admin_id: int,
    db: AsyncSession
):
    suggestion = await get_by_ticket(ticket_id, db)
    return await update_suggestion(suggestion, data, admin_id, db)