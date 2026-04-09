from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import SessionLocal
from app import crud, schemas

router = APIRouter(prefix="/events", tags=["Events"])

def get_db():
    db = SessionLocal()
    yield db

@router.post("/")
def create_event(event: schemas.EventBase, db: Session = Depends(get_db)):
    return crud.create_event(db, event)