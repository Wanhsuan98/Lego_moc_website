from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime


# ── Auth ──────────────────────────────────────────────────────────────────────

class UserSignup(BaseModel):
    username: str
    email: EmailStr
    password: str
    gender: Optional[str] = None


class UserLogin(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    """登入成功後回傳的 Token 格式"""
    access_token: str
    token_type: str = "bearer"
    user: dict  # 帶上基本使用者資訊方便前端使用


# ── MOC ───────────────────────────────────────────────────────────────────────

class MOCCreate(BaseModel):
    """創作者上架 MOC 時的輸入格式（creator_id 由 JWT Token 取得，不需前端傳入）"""
    title: str
    description: Optional[str] = None
    price: Optional[float] = None          # None 表示「接受出價」
    instructions_url: Optional[str] = None
    image_url: Optional[str] = None
    rb_theme_id: Optional[int] = None
    rb_theme_name: Optional[str] = None
    rb_base_set_num: Optional[str] = None
    part_count: Optional[int] = None


class MOCUpdate(BaseModel):
    """更新 MOC 時允許部份欄位更新"""
    title: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    instructions_url: Optional[str] = None
    image_url: Optional[str] = None
    rb_theme_id: Optional[int] = None
    rb_theme_name: Optional[str] = None
    rb_base_set_num: Optional[str] = None
    part_count: Optional[int] = None


class MOCResponse(BaseModel):
    """回傳給前端的 MOC 格式"""
    id: int
    title: str
    description: Optional[str]
    price: Optional[float]
    instructions_url: Optional[str]
    image_url: Optional[str]
    rb_theme_id: Optional[int]
    rb_theme_name: Optional[str]
    rb_base_set_num: Optional[str]
    part_count: Optional[int]
    creator_id: int
    created_at: datetime

    class Config:
        from_attributes = True  # 允許從 SQLAlchemy model 直接轉換


# ── Order ─────────────────────────────────────────────────────────────────────

class OrderCreate(BaseModel):
    """買家出價時的輸入格式（buyer_id 由 JWT Token 取得，不需前端傳入）"""
    offer_price: Optional[float] = None


class OrderResponse(BaseModel):
    id: int
    moc_id: int
    buyer_id: int
    offer_price: Optional[float]
    status: str
    created_at: datetime

    class Config:
        from_attributes = True
