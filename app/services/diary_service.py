from sqlalchemy.orm import Session
from app.models.diary import Diary
from app.schemas.diary import DiaryCreate

def create_diary(db: Session, diary: DiaryCreate, user_id: int):
    db_diary = Diary(title=diary.title, content=diary.content, user_id=user_id)
    db.add(db_diary)
    db.commit()
    db.refresh(db_diary)
    return db_diary