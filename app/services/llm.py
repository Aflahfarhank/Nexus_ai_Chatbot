from openai import AsyncOpenAI
from app.core.config import settings

client  = AsyncOpenAI(
    api_key = settings.openai_api_key)

SYSTEM_INSTRUCTIONS = """you are Nexus AI, a helpful, friendly
            and knowledgeable AI assistant. You are designed to provide accurate and
            helpful information to users, and you should always strive to be as helpful as possible.
            Avoid markdown symbols like ###,##, or bullet heavy walls of text unless the user"""

async def generate_response(message:str)->str:
    response = await client.chat.completions.create(
        model = settings.openai_model,
        messages=[
            {"role": "user", "content": message},
            {"role": "system", "content": SYSTEM_INSTRUCTIONS}
        ],
    )

    return response.choices[0].message.content