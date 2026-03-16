from typing import Optional, List
from fastapi import APIRouter, HTTPException, Depends, Query
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import MOC, Order, User
from ..schemas import MOCCreate, MOCUpdate, MOCResponse, OrderCreate, OrderResponse
from ..dependencies import get_current_user

router = APIRouter(prefix="/api/mocs", tags=["mocs"])


# ── MOC CRUD ──────────────────────────────────────────────────────────────────

@router.get("", response_model=List[MOCResponse])
async def list_mocs(
    search: Optional[str] = Query(None, description="搜尋 MOC 名稱或描述"),
    theme_id: Optional[int] = Query(None, description="依 Rebrickable 主題篩選"),
    min_price: Optional[float] = Query(None),
    max_price: Optional[float] = Query(None),
    creator_id: Optional[int] = Query(None),
    skip: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
    db: Session = Depends(get_db),
):
    """列出所有 MOC，支援搜尋與篩選（公開，不需登入）"""
    query = db.query(MOC)

    if search:
        query = query.filter(
            MOC.title.ilike(f"%{search}%") | MOC.description.ilike(f"%{search}%")
        )
    if theme_id is not None:
        query = query.filter(MOC.rb_theme_id == theme_id)
    if min_price is not None:
        query = query.filter(MOC.price >= min_price)
    if max_price is not None:
        query = query.filter(MOC.price <= max_price)
    if creator_id is not None:
        query = query.filter(MOC.creator_id == creator_id)

    return query.order_by(MOC.created_at.desc()).offset(skip).limit(limit).all()


@router.get("/{moc_id}", response_model=MOCResponse)
async def get_moc(moc_id: int, db: Session = Depends(get_db)):
    """查詢單一 MOC 詳情（公開，不需登入）"""
    moc = db.query(MOC).filter(MOC.id == moc_id).first()
    if not moc:
        raise HTTPException(status_code=404, detail="MOC not found")
    return moc


@router.post("", response_model=MOCResponse, status_code=201)
async def create_moc(
    moc_data: MOCCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """創作者上架新 MOC（需要登入）"""
    new_moc = MOC(
        **moc_data.model_dump(),
        creator_id=current_user.id,
    )
    db.add(new_moc)
    db.commit()
    db.refresh(new_moc)
    return new_moc


@router.patch("/{moc_id}", response_model=MOCResponse)
async def update_moc(
    moc_id: int,
    moc_data: MOCUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """更新 MOC 資料，只有自己的 MOC 才能改（需要登入）"""
    moc = db.query(MOC).filter(MOC.id == moc_id).first()
    if not moc:
        raise HTTPException(status_code=404, detail="MOC not found")
    if moc.creator_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to update this MOC")

    for field, value in moc_data.model_dump(exclude_unset=True).items():
        setattr(moc, field, value)

    db.commit()
    db.refresh(moc)
    return moc


@router.delete("/{moc_id}", status_code=204)
async def delete_moc(
    moc_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """下架 MOC，只有自己的 MOC 才能刪（需要登入）"""
    moc = db.query(MOC).filter(MOC.id == moc_id).first()
    if not moc:
        raise HTTPException(status_code=404, detail="MOC not found")
    if moc.creator_id != current_user.id:
        raise HTTPException(status_code=403, detail="Not authorized to delete this MOC")

    db.delete(moc)
    db.commit()


# ── Orders ────────────────────────────────────────────────────────────────────

@router.post("/{moc_id}/orders", response_model=OrderResponse, status_code=201)
async def place_order(
    moc_id: int,
    order_data: OrderCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """買家對 MOC 出價（需要登入）"""
    moc = db.query(MOC).filter(MOC.id == moc_id).first()
    if not moc:
        raise HTTPException(status_code=404, detail="MOC not found")
    if moc.creator_id == current_user.id:
        raise HTTPException(status_code=400, detail="Cannot place order on your own MOC")

    new_order = Order(
        moc_id=moc_id,
        buyer_id=current_user.id,
        offer_price=order_data.offer_price,
        status="pending",
    )
    db.add(new_order)
    db.commit()
    db.refresh(new_order)
    return new_order


@router.get("/{moc_id}/orders", response_model=List[OrderResponse])
async def list_orders(
    moc_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    """查詢某 MOC 的所有出價（只有創作者本人可以看）"""
    moc = db.query(MOC).filter(MOC.id == moc_id).first()
    if not moc:
        raise HTTPException(status_code=404, detail="MOC not found")
    if moc.creator_id != current_user.id:
        raise HTTPException(status_code=403, detail="Only the creator can view orders")

    return db.query(Order).filter(Order.moc_id == moc_id).all()
