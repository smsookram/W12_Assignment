from fastapi import APIRouter, HTTPException
from schemas.user import (
    UserCreate,
    UserResponse,
    UserLogin,
    TokenResponse
)
from core.security import hash_password, verify_password, create_access_token

router = APIRouter(prefix="/auth", tags=["Auth"])

# TEMP in-memory user store (allowed for now)
fake_users_db = {}

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    if user.email in fake_users_db:
        raise HTTPException(status_code=400, detail="User already exists")

    hashed = hash_password(user.password)

    fake_users_db[user.email] = {
        "email": user.email,
        "password": hashed,
        "role": "user"
    }

    return {
        "id": "1",
        "email": user.email,
        "role": "user"
    }


@router.post("/login", response_model=TokenResponse)
def login(user: UserLogin):
    db_user = fake_users_db.get(user.email)

    if not db_user:
        raise HTTPException(status_code=401, detail="Invalid credentials")

    if not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")

    token = create_access_token(
        {"sub": user.email, "role": db_user["role"]}
    )

    return {
        "access_token": token,
        "token_type": "bearer"
    }

