from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import update_user_segments, get_user_segment
from app.schemas import UserSegmentsUpdate

router = APIRouter()

@router.post("/users/{user_id}/segments")
def update(
    user_id: int,
    update_data: UserSegmentsUpdate,
    db: Session = Depends(get_db)
):
    return update_user_segments(
        db,
        user_id,
        update_data
    )

@router.get("/users/{user_id}/segments")
def get(user_id: int,
        db: Session = Depends(get_db)):
    return get_user_segment(db, user_id)