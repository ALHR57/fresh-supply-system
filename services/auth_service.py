from sqlalchemy.orm import Session
from models.user import UserModel
from schemas.user_schema import UserCreate
from fastapi import HTTPException, status

class AuthService:
    @staticmethod
    def register_user(db: Session, user_data: UserCreate):
        if user_data.role not in ["admin", "inspector", "staff"]:
            raise HTTPException(status_code=400, detail="صلاحية المستخدم غير صالحة")
        existing = db.query(UserModel).filter(UserModel.username == user_data.username).first()
        if existing:
            raise HTTPException(status_code=400, detail="اسم المستخدم مسجل مسبقاً")
        db_user = UserModel(
            username=user_data.username,
            hashed_password=f"hashed_{user_data.password}",
            role=user_data.role
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user

    @staticmethod
    def check_permission(db: Session, username: str, allowed_roles: list):
        user = db.query(UserModel).filter(UserModel.username == username).first()
        if not user or user.role not in allowed_roles:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="غير مصرح لك بتنفيذ هذه العملية"
            )
        return user
