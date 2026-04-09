from sqlalchemy.orm import Session
from app import models

def get_employees(db: Session):
    return db.query(models.Employee).all()

def create_employee(db: Session, data):
    emp = models.Employee(**data.dict())
    db.add(emp)
    db.commit()
    db.refresh(emp)
    return emp

def create_event(db: Session, data):
    event = models.Event(**data.dict())
    db.add(event)
    db.commit()
    return event

def create_timeoff(db: Session, data):
    t = models.TimeOff(**data.dict())
    db.add(t)
    db.commit()
    return t