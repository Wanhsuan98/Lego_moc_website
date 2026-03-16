import bcrypt
from fastapi import APIRouter, HTTPException, Depends, status
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import User
from ..schemas import UserSignup, UserLogin, Token
from ..dependencies import create_access_token

router = APIRouter(prefix="/api", tags=["auth"])


# ── 工具函式 ──────────────────────────────────────────────────────────────────

def get_password_hash(password: str) -> str:
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode("utf-8"), salt)
    return hashed.decode("utf-8")


def verify_password(plain_password: str, hashed_password: str) -> bool:
    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8"),
    )


# ── 路由 ──────────────────────────────────────────────────────────────────────

@router.post("/signup")
async def signup(user: UserSignup, db: Session = Depends(get_db)):
    if db.query(User).filter(User.username == user.username).first():
        raise HTTPException(status_code=400, detail="Username already registered")

    if db.query(User).filter(User.email == user.email).first():
        raise HTTPException(status_code=400, detail="Email already registered")

    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=get_password_hash(user.password),
        gender=user.gender,
    )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {"success": True, "message": "Signup successful!", "user": {"username": new_user.username}}


@router.post("/login", response_model=Token)
async def login(user: UserLogin, db: Session = Depends(get_db)):
    db_user = db.query(User).filter(User.username == user.username).first()

    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
        )

    # JWT Token，sub 存 user.id（字串）
    access_token = create_access_token(data={"sub": str(db_user.id)})

    return Token(
        access_token=access_token,
        token_type="bearer",
        user={
            "id": db_user.id,
            "username": db_user.username,
            "email": db_user.email,
        },
    )
