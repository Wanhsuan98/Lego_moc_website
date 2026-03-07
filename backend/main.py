import os
from fastapi import FastAPI, HTTPException, Depends, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr
from typing import Optional, List
from sqlalchemy import Column, Integer, String, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
import bcrypt
import uvicorn

# --- 1. 資料庫設定 (SQLite) ---
SQLALCHEMY_DATABASE_URL = "sqlite:///./lego_moc.db"
# check_same_thread=False 用於允許 FastAPI 的多執行緒操作
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# --- 2. 資料庫模型 ---
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    gender = Column(String, nullable=True)

# 建立資料表
Base.metadata.create_all(bind=engine)

# --- 3. 安全性設定 (密碼雜湊) ---
def get_password_hash(password: str):
    # 將密碼轉為 bytes 並加上 salt 後進行雜湊
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password.encode('utf-8'), salt)
    return hashed.decode('utf-8')

def verify_password(plain_password: str, hashed_password: str):
    # 比對明文密碼與雜湊後的密碼
    return bcrypt.checkpw(
        plain_password.encode('utf-8'), 
        hashed_password.encode('utf-8')
    )

# --- 4. FastAPI 設定 ---
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 取得資料庫連線的 Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# --- 5. 資料驗證模型 ---
class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str
    gender: Optional[str] = None

class UserLogin(BaseModel):
    username: str
    password: str

# --- 6. API 路徑 ---

@app.get("/")
def read_root():
    return {"message": "Hello! LEGO MOC Backend with SQLAlchemy is running!"}

@app.post("/api/signup")
async def signup(user: UserSignup, db: Session = Depends(get_db)):
    # 檢查用戶名是否重複
    db_user = db.query(User).filter(User.username == user.username).first()
    if db_user:
        raise HTTPException(status_code=400, detail="Username already registered")
    
    # 檢查 Email 是否重複
    db_email = db.query(User).filter(User.email == user.email).first()
    if db_email:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # 建立新用戶並雜湊加密密碼
    hashed_password = get_password_hash(user.password)
    new_user = User(
        username=user.username,
        email=user.email,
        hashed_password=hashed_password,
        gender=user.gender
    )
    
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {"success": True, "message": "Signup successful!", "user": {"username": new_user.username}}

@app.post("/api/login")
async def login(user: UserLogin, db: Session = Depends(get_db)):
    # 查找用戶
    db_user = db.query(User).filter(User.username == user.username).first()
    
    # 驗證用戶存在且比對雜湊後的密碼
    if not db_user or not verify_password(user.password, db_user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password"
        )
    
    return {
        "success": True, 
        "user": {"username": db_user.username, "email": db_user.email}
    }

import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
