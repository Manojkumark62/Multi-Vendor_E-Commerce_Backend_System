from fastapi import Depends,HTTPException,status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError
from utils.jwt_handle import verify_token

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

VALID_ROLES = ["Super Admin","Vendor","Customer"]

def get_current_user(token: str = Depends(oauth2_scheme)):
    payload = verify_token(token)

    print("CURRENT USER =", payload)

    if payload is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid token"
        )

    return payload

def super_admin_required(current_user: dict = Depends(get_current_user)):
    if current_user.get("role") != "Super Admin":  # Fixed: split line
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Super Admin access required")
    return current_user

def vendor_required(current_user: dict = Depends(get_current_user)):
    if current_user.get("role") != "Vendor":  # Fixed: split line
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Vendor access required")
    return current_user

def customer_required(current_user: dict = Depends(get_current_user)):
    if current_user.get("role") != "Customer":  # Fixed: split line
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail="Customer access required")
    return current_user