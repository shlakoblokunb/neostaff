from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud, schemas

router = APIRouter(prefix="/timeoff", tags=["TimeOff"])

def get_db():
    db = SessionLocal()
    yield db

@router.post("/")
def create_timeoff(t: schemas.TimeOffBase, db: Session = Depends(get_db)):
    return crud.create_timeoff(db, t)