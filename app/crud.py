from fastapi import HTTPException
from app.models import Segment, User, UserSegment
from app.schemas import SegmentCreate, UserSegmentsUpdate
from sqlalchemy.orm import Session


def create_segment(db: Session, segment: SegmentCreate):
    existing_segment = (
        db.query(Segment)
        .filter(Segment.slug == segment.slug)
        .first()
    )
    if existing_segment is not None:
        raise HTTPException(
            status_code=409,
            detail="Сегмент уже существует"
        )
    new_segment = Segment(slug=segment.slug)
    db.add(new_segment)
    db.commit()
    db.refresh(new_segment)
    return new_segment

def delete_segment(db: Session, slug: str):
    segment_to_delete = (
        db.query(Segment)
        .filter(Segment.slug == slug)
        .first()
    )

    if segment_to_delete is None:
        raise HTTPException(
            status_code=404,
            detail="Сегмент не найден"
        )

    db.query(UserSegment).filter(
        UserSegment.segment_id == segment_to_delete.id
    ).delete()

    db.delete(segment_to_delete)
    db.commit()

    return {
        "message": f"Сегмент {slug} удален"
    }

def update_user_segments(db: Session, user_id: int, update_data:UserSegmentsUpdate):
    user = db.get(User, user_id)
    if user is None:
        user = User(id=user_id)
        db.add(user)
        db.flush()
    for slug in update_data.add_segments:
        segment = db.query(Segment).filter(
            Segment.slug == slug
        ).first()

        if segment is None:
            raise HTTPException(status_code = 404, detail = "Сегмент не найден!")
        existing_relation = (
            db.query(UserSegment)
            .filter(
                UserSegment.user_id == user.id,
                UserSegment.segment_id == segment.id
            )
            .first()
        )

        if existing_relation is None:
            db.add(
                UserSegment(
                    user_id=user.id,
                    segment_id=segment.id
                )
            )

    for slug in update_data.remove_segments:
        segment = (
            db.query(Segment)
            .filter(Segment.slug == slug)
            .first()
        )
        if segment is None:
            continue
        relation = (
            db.query(UserSegment)
            .filter(
                UserSegment.user_id == user.id,
                UserSegment.segment_id == segment.id
            )
            .first()
        )
        if relation is not None:
            db.delete(relation)
    db.commit()
    return {
            "message": "Сегменты обновлены"
        }

def get_user_segment(db: Session, user_id: int):
    user = db.get(User, user_id)
    if user is None:
        raise HTTPException(status_code=404, detail=f"Пользователь с таким id не найден!")
    relations = (
        db.query(UserSegment)
        .filter(UserSegment.user_id == user.id)
        .all()
    )
    segments = [db.query(Segment).filter(
    Segment.id == relation.segment_id
    ).first().slug for relation in relations]
    return {
        "user_id": user.id,
        "segments": segments
    }