from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Session as DBSession
from src.dependencies import require_role

router = APIRouter(prefix="/sessions")


@router.post("/")
def create_session(
    data: dict, db: Session = Depends(get_db), user=Depends(require_role(["trainer"]))
):

    session = DBSession(
        batch_id=data["batch_id"],
        trainer_id=user["user_id"],
        title=data["title"],
        date=data["date"],
        start_time=data["start_time"],
        end_time=data["end_time"],
    )

    db.add(session)
    db.commit()

    return {"message": "Session created"}
