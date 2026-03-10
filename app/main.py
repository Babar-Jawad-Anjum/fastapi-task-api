from fastapi import FastAPI
from app.routers import tasks, user

app = FastAPI()


app.include_router(user.router)
app.include_router(tasks.router)


@app.get("/")
def root():
    return {"message": "Server is running..."}