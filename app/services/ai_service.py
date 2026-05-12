from openai import AsyncOpenAI
from app.core.config import settings

client = AsyncOpenAI(api_key=settings.OPENAI_API_KEY)

async def generate_suggestion(title: str, description: str) -> str:
    response = await client.chat.completions.create(
        model="gpt-3.5-turbo",
        messages=[
            {
                "role": "system",
                "content": "You are a technical support assistant. Give clear step-by-step solutions."
            },
            {
                "role": "user", 
                "content": f"Problem: {title}\nDescription: {description}"
            }
        ]
    )
    return response.choices[0].message.content