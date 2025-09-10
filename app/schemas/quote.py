from pydantic import BaseModel

class QuoteBase(BaseModel):
    text: str
    author: str

class QuoteResponse(QuoteBase):
    id: int

    class Config:
        from_attributes = True