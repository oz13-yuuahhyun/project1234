from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.quote import QuoteResponse
from app.services import quote_service
import asyncio

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=QuoteResponse)
def add_quote(db: Session = Depends(get_db)):
    quote_data = asyncio.run(quote_service.fetch_external_quote())
    return quote_service.save_quote(db, quote_data)

@router.get("/", response_model=list[QuoteResponse])
def list_quotes(db: Session = Depends(get_db)):
    return db.query(quote_service.Quote).all()