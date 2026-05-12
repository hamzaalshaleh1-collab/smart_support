from app.models.ai_suggestion import Ai_suggestions
from app.schemas.ai_suggestion import AiSuggestion_review
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

async def create_ai_suggestion(
    ticket_id:int,
    content : str,
    db:AsyncSession
):
    new_suggestion = Ai_suggestions(
        ticket_id = ticket_id,
        content = content,
        status = "pending"
    )

    db.add(new_suggestion)

    await db.commit()
    await db.refresh(new_suggestion)

    return new_suggestion

async def get_by_ticket_id(
    ticket_id:int,
    db:AsyncSession
):
    result = await db.execute(select(Ai_suggestions).where(Ai_suggestions.ticket_id == ticket_id))
    ai_suggestion = result.scalar_one_or_none()

    return ai_suggestion

async def get_pending(
    db:AsyncSession
):
    result = await db.execute(select(Ai_suggestions).where(Ai_suggestions.status == "pending"))
    return result.scalars().all()

async def update_suggestion(suggestion: Ai_suggestions, data: AiSuggestion_review, admin_id: int, db: AsyncSession):
    suggestion.status = data.status
    suggestion.reviewed_by = admin_id
    if data.final_content:
        suggestion.final_content = data.final_content
    await db.commit()
    await db.refresh(suggestion)
    return suggestion