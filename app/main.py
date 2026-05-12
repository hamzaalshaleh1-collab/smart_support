from fastapi import FastAPI
from app.database import engine, Base
from app.api.v1 import auth, tickets, messages, suggestions

app = FastAPI(title="Smart Tech Support")


@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(auth.router)
app.include_router(tickets.router)
app.include_router(messages.router)
app.include_router(suggestions.router)