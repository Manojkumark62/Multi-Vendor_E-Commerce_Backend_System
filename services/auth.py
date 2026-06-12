from sqlalchemy.orm import Session
from fastapi import HTTPException,status
from models.user import User
from models.role import Role
from utils.hashing import hash_password, verify_password
from utils.jwt_handle import create_access_token, verify_token, create_refresh_token
from dependencies.logging import log_info, log_error
import secrets

VALID_ROLES = ["Super Admin","Vendor","Customer"]

def register_user(db: Session, name: str, email: str, phone: str, password: str, role: str):
    if role not in VALID_ROLES:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid role")  # Fixed: proper spacing
    existing_user = db.query(User).filter(User.email == email).first()
    if existing_user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Email already registered")  # Fixed: proper spacing
    role_obj = db.query(Role).filter(Role.name == role).first()
    if not role_obj:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Role not found")  # Fixed: proper spacing
    user = User(name=name, email=email, phone=phone, password=hash_password(password), role_id=role_obj.id, status=True)  # Fixed: single line
    db.add(user)
    db.commit()
    db.refresh(user)
    log_info(f"User registered: {email}")
    return {"success": True, "message": "Registration successful", "user": {"name": user.name, "email": user.email, "role": role_obj.name, "status": "Active" if user.status else "Inactive"}}  # Fixed: single line

def login_user(db, email, password):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=400, detail="Invalid credentials")  # Fixed: single line
    if not verify_password(password, user.password):
        raise HTTPException(status_code=400, detail="Invalid credentials")  # Fixed: single line
    role = db.query(Role).filter(Role.id == user.role_id).first()
    access_token = create_access_token({"user_id": user.id, "email": user.email, "role": role.name})  # Fixed: single line
    refresh_token = create_refresh_token({"user_id": user.id})
    return {"access_token": access_token, "refresh_token": refresh_token, "token_type": "bearer"}  # Fixed: single line



def refresh_access_token(refresh_token: str):
    payload = verify_token(refresh_token)
    if not payload:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    if payload.get("token_type") != "refresh":
        raise HTTPException(status_code=401, detail="Invalid token type")
    access_token = create_access_token({
        "user_id": payload.get("user_id"),
        "email": payload.get("email"),
        "role": payload.get("role"),
        "token_type": "access"
    })
    return {"success": True, "access_token": access_token, "token_type": "bearer"}


def change_password(db: Session, user_id: int, current_password: str, new_password: str):
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")  # Fixed: single line
    if not verify_password(current_password, user.password):
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Current password is incorrect")  # Fixed: single line
    user.password = hash_password(new_password)
    db.commit()
    log_info(f"Password changed for user id: {user_id}")
    return {"success": True, "message": "Password changed successfully"}  # Fixed: single line

def forgot_password(db: Session, email: str):
    user = db.query(User).filter(User.email == email).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")  # Fixed: single line
    reset_token = secrets.token_urlsafe(32)
    user.reset_token = reset_token
    db.commit()
    log_info(f"Password reset requested: {email}")
    return {"success": True, "message": "Reset token generated", "reset_token": reset_token}  # Fixed: single line

def reset_password(db: Session, token: str, password: str):
    user = db.query(User).filter(User.reset_token == token).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Invalid reset token")  # Fixed: single line
    user.password = hash_password(password)
    user.reset_token = None
    db.commit()
    log_info(f"Password reset completed: {user.email}")
    return {"success": True, "message": "Password reset successful"}  # Fixed: single line