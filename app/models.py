from sqlalchemy import Column, Integer, String, Date, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from app.database import Base

class Employee(Base):
    __tablename__ = "employees"

    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String)
    last_name = Column(String)
    department = Column(String)
    position = Column(String)
    hire_date = Column(Date)
    is_active = Column(Boolean, default=True)
    about = Column(String)

    events = relationship("Event", back_populates="employee")
    timeoffs = relationship("TimeOff", back_populates="employee")


class Event(Base):
    __tablename__ = "events"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    type = Column(String)
    title = Column(String)
    description = Column(String)
    date = Column(Date)

    employee = relationship("Employee", back_populates="events")


class TimeOff(Base):
    __tablename__ = "timeoffs"

    id = Column(Integer, primary_key=True)
    employee_id = Column(Integer, ForeignKey("employees.id"))
    type = Column(String)  # vacation / sick / day off
    start_date = Column(Date)
    end_date = Column(Date)

    employee = relationship("Employee", back_populates="timeoffs")