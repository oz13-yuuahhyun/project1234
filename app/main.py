from fastapi import FastAPI
from app.routers import user,diary

app=FastAPI(title="일기장")

app.include_router(user.router, prefix="/users",tags=["Users"])
app.include_router(diary.router, prefix="/diaries",tags=["Diaries"])

@app.get('/')
def root():


    return{"yuudongsung"}