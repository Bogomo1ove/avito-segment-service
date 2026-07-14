from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.crud import create_segment, delete_segment, update_user_segments, get_user_segment
from app.schemas import SegmentCreate, SegmentRead, UserSegmentsUpdate, MessageResponse, UserSegmentsResponse

router = APIRouter()

@router.post(
    "/segments",
    response_model=SegmentRead
)
def create(segment: SegmentCreate,
    db: Session = Depends(get_db)):
    return create_segment(db, segment)

@router.delete("/segments/{slug}",
               response_model=MessageResponse)
def delete(slug: str,
           db: Session = Depends(get_db)):
    return delete_segment(db, slug)

@router.post("/users/{user_id}/segments",
             response_model=MessageResponse)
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

@router.get(
    "/users/{user_id}/segments",
    response_model=UserSegmentsResponse
)
def get(
    user_id: int,
    db: Session = Depends(get_db)
):
    return get_user_segment(
        db,
        user_id
    )