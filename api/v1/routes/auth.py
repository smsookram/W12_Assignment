from fastapi import APIRouter
from schemas.user import UserCreate, UserResponse

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/register", response_model=UserResponse)
def register(user: UserCreate):
    return {
        "id": str(1),
        "email": user.email,
        "role": "user"
    }

