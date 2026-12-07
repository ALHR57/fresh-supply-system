from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from core.database import get_db
from schemas.user_schema import UserCreate, UserResponse
from services.auth_service import AuthService

router = APIRouter()

@router.post("/register", response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    return AuthService.register_user(db, user)

@router.get("/verify-role")
def verify_role(username: str, required_role: str, db: Session = Depends(get_db)):
    user = AuthService.check_permission(db, username, [required_role])
    return {"status": "AUTHORIZED", "username": user.username, "role": user.role}
