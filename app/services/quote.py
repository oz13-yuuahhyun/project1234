from sqlalchemy.orm import Session
from app.models.quote import Quote
from app.schemas.quote import QuoteBase
import httpx

ZEN_QUOTES_URL = "https://zenquotes.io/api/random"

def save_quote(db: Session, quote: QuoteBase):
    db_quote = Quote(text=quote.text, author=quote.author)
    db.add(db_quote)
    db.commit()
    db.refresh(db_quote)
    return db_quote

async def fetch_external_quote():
    async with httpx.AsyncClient() as client:
        res = await client.get(ZEN_QUOTES_URL)
        data = res.json()[0]
        return QuoteBase(text=data["q"], author=data["a"])