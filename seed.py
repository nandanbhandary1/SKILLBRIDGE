from src.database import SessionLocal
from src.models import User

db = SessionLocal()

db.add(User(name="Trainer", email="t@mail.com", hashed_password="123", role="trainer"))
db.add(User(name="Student", email="s@mail.com", hashed_password="123", role="student"))

db.commit()