from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.deps import get_db
from app.core.config import settings
from app.schemas.url import URLCreate, URLInfo
from app.services import url_service
from fastapi.responses import RedirectResponse

router = APIRouter()


@router.post("/", response_model=URLInfo, status_code=status.HTTP_201_CREATED)
def shorten_url(payload: URLCreate, db: Session = Depends(get_db)):
    db_url = url_service.create_short_url(db=db, target_url=str(payload.target_url))
    return URLInfo(
        target_url=db_url.target_url,
        short_code=db_url.short_code,
        short_url=f"{settings.BASE_URL.rstrip('/')}/{db_url.short_code}",
        clicks=db_url.clicks,
        created_at=db_url.created_at,
    )


@router.get("/{short_code}/stats", response_model=URLInfo)
def get_url_stats(short_code: str, db: Session = Depends(get_db)):
    db_url = url_service.get_url_by_code(db=db, short_code=short_code)
    if not db_url:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="لینک مورد نظر یافت نشد")

    return URLInfo(
        target_url=db_url.target_url,
        short_code=db_url.short_code,
        short_url=f"{settings.BASE_URL.rstrip('/')}/{db_url.short_code}",
        clicks=db_url.clicks,
        created_at=db_url.created_at,
    )


@router.get("/{short_code}")
def redirect_to_target(short_code: str, db: Session = Depends(get_db)):
    """هدایت به لینک اصلی و افزایش آمار کلیک"""
    db_url = url_service.get_url_by_code(db=db, short_code=short_code)
    if not db_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="لینک مورد نظر یافت نشد"
        )
    
    # افزایش تعداد کلیک با تابع جدیدی که ساختی
    url_service.increment_clicks(db=db, db_url=db_url)
    
    return RedirectResponse(url=db_url.target_url, status_code=307)