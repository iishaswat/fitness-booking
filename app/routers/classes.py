from datetime import datetime
from zoneinfo import ZoneInfo

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import FitnessClass, User
from app.schemas import ClassCreate, ClassResponse
from app.dependencies import get_current_user

router = APIRouter(tags=["Classes"])

IST = ZoneInfo("Asia/Kolkata")


@router.post("/classes", response_model=ClassResponse)
def create_class(
    fitness_class: ClassCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):

    if fitness_class.availableSlots <= 0:
        raise HTTPException(
            status_code=400,
            detail="Available slots must be greater than zero."
        )

    new_class = FitnessClass(
        name=fitness_class.name,
        date_time=fitness_class.dateTime.astimezone(IST),
        instructor=fitness_class.instructor,
        available_slots=fitness_class.availableSlots,
    )

    db.add(new_class)
    db.commit()
    db.refresh(new_class)

    return new_class


@router.get("/classes", response_model=list[ClassResponse])
def get_classes(db: Session = Depends(get_db)):

    classes = (
        db.query(FitnessClass)
        .filter(FitnessClass.date_time >= datetime.now(IST))
        .order_by(FitnessClass.date_time)
        .all()
    )

    return classes