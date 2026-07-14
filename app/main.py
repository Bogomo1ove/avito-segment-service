from fastapi import FastAPI
from app.database import Base, engine
from app.routers.segments import router as segments_router
from app.routers.users import router as users_router

app = FastAPI()

app.include_router(segments_router)
app.include_router(users_router)

Base.metadata.create_all(bind=engine)


@app.get("/")
def hello():
    return {"message": "Hello Avito"}