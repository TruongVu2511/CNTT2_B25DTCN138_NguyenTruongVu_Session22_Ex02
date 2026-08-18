from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database import get_db
from schemas.user_schema import UserRegisterSchema, UserLoginSchema, UserResponseSchema
from service import auth_service

router = APIRouter(prefix="/api/v1/medical", tags=["Auth"])

@router.post("/register", response_model=UserResponseSchema)
def register(user_in: UserRegisterSchema, db: Session = Depends(get_db)):
    user, error = auth_service.register_user(db, user_in)
    if error:
        raise HTTPException(status_code=400, detail=error)
    return user

@router.post("/login")
def login(user_in: UserLoginSchema, db: Session = Depends(get_db)):
    result, error = auth_service.login_user(db, user_in)
    if error:
        raise HTTPException(status_code=401, detail=error)
    return result
