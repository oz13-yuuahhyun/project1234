from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app.schemas.diary import DiaryCreate, DiaryResponse
from app.services.diary_service import create_diary

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=DiaryResponse)
def create_new_diary(diary: DiaryCreate, db: Session = Depends(get_db)):
    # 실제 구현에서는 user_id를 JWT에서 추출해야 함
    return create_diary(db, diary, user_id=1)