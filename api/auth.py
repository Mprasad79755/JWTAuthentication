from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from schemas import UserCreate, Login
from services.auth_service import register_user, login_user
from core.deps import get_db

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register")
def register(data: UserCreate, db: Session = Depends(get_db)):
    return register_user(db, data.email, data.password)

@router.post("/login")
def login(data: Login, db: Session = Depends(get_db)):
    
    tokens = login_user(db, data.email, data.password)
    if not tokens:
        raise HTTPException(401, "Invalid credentials")
    return tokens
