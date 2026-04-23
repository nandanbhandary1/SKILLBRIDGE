from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.database import get_db
from src.models import User
from src.routes.auth_routes import create_token
from passlib.context import CryptContext

router = APIRouter(prefix="/auth")

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


@router.post("/signup")
def signup(data: dict, db: Session = Depends(get_db)):
    user = User(
        name=data["name"],
        email=data["email"],
        hashed_password=pwd_context.hash(data["password"]),
        role=data["role"],
    )
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_token({"user_id": user.id, "role": user.role})
    return {"token": token}


@router.post("/login")
def login(data: dict, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == data["email"]).first()

    if not user or not pwd_context.verify(data["password"], user.hashed_password):
        return {"error": "Invalid credentials"}

    token = create_token({"user_id": user.id, "role": user.role})
    return {"token": token}
