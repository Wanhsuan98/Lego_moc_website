from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from datetime import datetime
from .database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    gender = Column(String, nullable=True)


class MOC(Base):
    __tablename__ = "mocs"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)             # MOC 名稱
    description = Column(String, nullable=True)        # 描述
    price = Column(Float, nullable=True)               # 定價（None = 接受出價）
    instructions_url = Column(String, nullable=True)   # 說明書連結/檔案
    image_url = Column(String, nullable=True)          # 封面圖片

    # Rebrickable 關聯資料（選填）
    rb_theme_id = Column(Integer, nullable=True)       # Rebrickable 主題 ID
    rb_theme_name = Column(String, nullable=True)      # 主題名稱
    rb_base_set_num = Column(String, nullable=True)    # 對應官方 Set
    part_count = Column(Integer, nullable=True)        # 零件數量

    # 關聯
    creator_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=datetime.utcnow)


class Order(Base):
    __tablename__ = "orders"

    id = Column(Integer, primary_key=True)
    moc_id = Column(Integer, ForeignKey("mocs.id"))
    buyer_id = Column(Integer, ForeignKey("users.id"))
    offer_price = Column(Float, nullable=True)         # 出價金額
    status = Column(String, default="pending")         # pending/accepted/rejected
    created_at = Column(DateTime, default=datetime.utcnow)
