from fastapi import APIRouter, Depends  # Fixed: proper spacing
from sqlalchemy.orm import Session
from database import get_db
from dependencies.auth import get_current_user
from fastapi.security import OAuth2PasswordRequestForm
from schemas.auth import *
from services.auth import *

router = APIRouter(prefix="/auth", tags=["Authentication"])  # Fixed: proper spacing

@router.post("/register")
def register(payload: RegisterRequest, db: Session = Depends(get_db)):
    return register_user(db, payload.name, payload.email, payload.phone, payload.password, payload.role)  # Fixed: moved to next line

@router.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    return login_user(db, form_data.username, form_data.password)  # Fixed: moved to next line

@router.post("/refresh-token")
def refresh_token(payload: RefreshTokenRequest):
    return refresh_access_token(payload.refresh_token)  # Fixed: moved to next line

@router.post("/change-password")
def update_password(payload: ChangePasswordRequest, user=Depends(get_current_user), db: Session = Depends(get_db)):
    return change_password(db, user["user_id"], payload.current_password, payload.new_password)  # Fixed: changed 'id' to 'user_id' to match JWT token

@router.post("/forgot-password")
def forgot_password_route(payload: ForgotPasswordRequest, db: Session = Depends(get_db)):
    return forgot_password(db, payload.email)  # Fixed: moved to next line

@router.post("/reset-password")
def reset_password_route(payload: ResetPasswordRequest, db: Session = Depends(get_db)):
    return reset_password(db, payload.token, payload.password)  # Fixed: moved to next line