from fastapi import FastAPI
from app.routers import tasks, user
from app.database import engine
from app import models


# Create tables in database
models.Base.metadata.create_all(bind=engine)


app = FastAPI()


app.include_router(user.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "Server is running..."}