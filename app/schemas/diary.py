from pydantic import BaseModel

class DiaryCreate(BaseModel):
    title: str
    content: str

class DiaryResponse(DiaryCreate):
    id: int
    user_id: int

    class Config:
        from_attributes = True