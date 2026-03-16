import os
import httpx
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

REBRICKABLE_API_KEY = os.getenv("REBRICKABLE_API_KEY", "")
RB_BASE = "https://rebrickable.com/api/v3"
RB_HEADERS = {"Authorization": f"key {REBRICKABLE_API_KEY}"}

router = APIRouter(prefix="/api/rebrickable", tags=["rebrickable"])


async def rb_get(path: str, params: dict = {}):
    """共用的 Rebrickable GET 請求封裝"""
    async with httpx.AsyncClient(timeout=10.0) as client:
        response = await client.get(
            f"{RB_BASE}{path}",
            headers=RB_HEADERS,
            params=params,
        )
    if response.status_code != 200:
        raise HTTPException(
            status_code=response.status_code,
            detail=f"Rebrickable API error: {response.text}",
        )
    return response.json()


# ── Themes ────────────────────────────────────────────────────────────────────

@router.get("/themes")
async def get_themes():
    """取得所有 LEGO 主題分類（供創作者上架時選擇標籤）"""
    return await rb_get("/lego/themes/", {"page_size": 1000})


@router.get("/themes/{theme_id}")
async def get_theme(theme_id: int):
    """取得單一主題詳情"""
    return await rb_get(f"/lego/themes/{theme_id}/")


# ── Sets ──────────────────────────────────────────────────────────────────────

@router.get("/sets")
async def search_sets(
    search: Optional[str] = Query(None, description="搜尋關鍵字"),
    theme_id: Optional[int] = Query(None, description="依主題 ID 篩選"),
    min_year: Optional[int] = Query(None),
    max_year: Optional[int] = Query(None),
    min_parts: Optional[int] = Query(None),
    max_parts: Optional[int] = Query(None),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    """搜尋 LEGO 官方 Sets（創作者上架時可用來找基礎 Set）"""
    params = {"page": page, "page_size": page_size}
    if search:
        params["search"] = search
    if theme_id is not None:
        params["theme_id"] = theme_id
    if min_year is not None:
        params["min_year"] = min_year
    if max_year is not None:
        params["max_year"] = max_year
    if min_parts is not None:
        params["min_parts"] = min_parts
    if max_parts is not None:
        params["max_parts"] = max_parts
    return await rb_get("/lego/sets/", params)


@router.get("/sets/{set_num}")
async def get_set(set_num: str):
    """取得單一官方 Set 資料（名稱、圖片、年份、零件數、主題）"""
    return await rb_get(f"/lego/sets/{set_num}/")


@router.get("/sets/{set_num}/parts")
async def get_set_parts(
    set_num: str,
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
):
    """取得 Set 的完整零件清單（供 MOC 詳情頁展示）"""
    return await rb_get(
        f"/lego/sets/{set_num}/parts/",
        {"page": page, "page_size": page_size, "inc_part_details": 1},
    )


@router.get("/sets/{set_num}/alternates")
async def get_set_alternates(set_num: str):
    """取得以此 Set 為基礎可以做出的 MOC Alternate Builds"""
    return await rb_get(f"/lego/sets/{set_num}/alternates/")
