from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app import models, schemas
from app.auth import hash_password

router = APIRouter(prefix="/users", tags=["Users"])


@router.post("/")
def create_user(user: schemas.UserCreate, db: Session = Depends(get_db)):

    db_user = models.User(
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return db_user
