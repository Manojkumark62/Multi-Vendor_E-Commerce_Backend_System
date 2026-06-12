from pydantic import BaseModel,EmailStr,Field
from typing import Optional

class RegisterRequest(BaseModel):
    name:str = Field(...,min_length=3,max_length=100)
    email:EmailStr
    phone:str
    password:str = Field(...,min_length=6,max_length=100)
    role:str

class RegisterResponse(BaseModel):
    success:bool
    message:str
    user:dict

class LoginRequest(BaseModel):
    email:EmailStr
    password:str

class LoginResponse(BaseModel):
    success:bool
    message:str
    access_token:str
    refresh_token:str
    token_type:str = "bearer"

class RefreshTokenRequest(BaseModel):
    refresh_token:str

class RefreshTokenResponse(BaseModel):
    success:bool
    message:str
    access_token:str
    token_type:str = "bearer"

class ChangePasswordRequest(BaseModel):
    current_password:str
    new_password:str = Field(...,min_length=6,max_length=100)

class ChangePasswordResponse(BaseModel):
    success:bool
    message:str

class ForgotPasswordRequest(BaseModel):
    email:EmailStr

class ForgotPasswordResponse(BaseModel):
    success:bool
    message:str

class ResetPasswordRequest(BaseModel):
    token:str
    password:str = Field(...,min_length=6,max_length=100)

class ResetPasswordResponse(BaseModel):
    success:bool
    message:str

class UserResponse(BaseModel):
    id:int
    name:str
    email:str
    phone:Optional[str] = None
    role:str

class TokenData(BaseModel):
    user_id:int
    email:str
    role:str

class MessageResponse(BaseModel):
    success:bool
    message:str
    user:dict