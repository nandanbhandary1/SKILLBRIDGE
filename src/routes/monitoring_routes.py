from fastapi import APIRouter, HTTPException, Request

router = APIRouter(prefix="/monitoring")


@router.get("/attendance")
def get_data(request: Request):
    token = request.headers.get("Authorization")

    if not token:
        raise HTTPException(401, "Missing token")

    return {"data": "read only"}


@router.post("/attendance")
def not_allowed():
    raise HTTPException(405, "Method not allowed")
