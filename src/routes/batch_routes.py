from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import Batch, BatchInvite, BatchStudent
from dependencies import require_role
import uuid
from datetime import datetime, timedelta

router = APIRouter(prefix="/batches")

@router.post("/")
def create_batch(data: dict, db: Session = Depends(get_db),
                 user=Depends(require_role(["trainer","institution"]))):
    batch = Batch(name=data["name"], institution_id=data["institution_id"])
    db.add(batch)
    db.commit()
    return {"message": "Batch created"}


@router.post("/{batch_id}/invite")
def invite(batch_id: int, db: Session = Depends(get_db),
           user=Depends(require_role(["trainer"]))):
    token = str(uuid.uuid4())

    invite = BatchInvite(
        batch_id=batch_id,
        token=token,
        created_by=user["user_id"],
        expires_at=datetime.utcnow() + timedelta(days=1)
    )

    db.add(invite)
    db.commit()

    return {"token": token}


@router.post("/join")
def join(data: dict, db: Session = Depends(get_db),
         user=Depends(require_role(["student"]))):

    invite = db.query(BatchInvite).filter(
        BatchInvite.token == data["token"]
    ).first()

    if not invite or invite.used:
        raise HTTPException(400, "Invalid invite")

    db.add(BatchStudent(
        batch_id=invite.batch_id,
        student_id=user["user_id"]
    ))

    invite.used = True
    db.commit()

    return {"message": "Joined batch"}