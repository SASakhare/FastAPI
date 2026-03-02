from fastapi import status, HTTPException, Depends
from .. import models
from ..database import engine, Base, SessionLocal, get_db
from sqlalchemy.orm import Session
from ..schemas import *
from .. import utils
from fastapi import APIRouter


router = APIRouter(
    prefix='/users',
    tags=["Users"]
)


@router.post("/", status_code=status.HTTP_201_CREATED, response_model=UserOut)
def create_user(user: UserCreate, db: Session = Depends(get_db)):

    # ^ hashing the password
    user.password = utils.hash(user.password)

    user = models.User(**user.model_dump())

    isUser = db.query(models.User).filter(models.User.email == user.email).first()

    if isUser is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"user with email '{user.email}' already exist.",
        )

    db.add(user)
    db.commit()
    db.refresh(user)

    return user


@router.get("/{id}", response_model=UserOut)
def get_user(id: int, db: Session = Depends(get_db)):

    user = db.query(models.User).filter(models.User.id == id).first()

    if user is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"user with '{id}' does not exist.",
        )

    return user
