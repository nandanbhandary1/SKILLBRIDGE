from fastapi import FastAPI
from src.database import Base, engine
from src.routes import auth_routes, batch_routes, session_routes, attendance_routes, monitoring_routes
app = FastAPI()

Base.metadata.create_all(bind=engine)

app.include_router(auth_routes.router)
app.include_router(batch_routes.router)
app.include_router(session_routes.router)
app.include_router(attendance_routes.router)
app.include_router(monitoring_routes.router)