from pathlib import Path

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, RedirectResponse
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.api.v1.router import api_router
from app.core.config import settings
from app.db.session import Base, engine
from app.models.url import URLItem  # Ensure model metadata is registered.
from app.services import url_service

# Create database tables on startup/import.
Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.PROJECT_NAME)

allowed_origins = [
    origin.strip()
    for origin in settings.CORS_ORIGINS.split(",")
    if origin.strip()
]
if allowed_origins:
    app.add_middleware(
        CORSMiddleware,
        allow_origins=allowed_origins,
        allow_credentials=False,
        allow_methods=["GET", "POST", "OPTIONS"],
        allow_headers=["Content-Type", "Accept"],
    )

app.include_router(api_router, prefix="/api/v1")


@app.get("/", include_in_schema=False)
def frontend():
    index_file = Path(__file__).resolve().parent.parent / "index.html"
    return FileResponse(index_file)


@app.get("/{short_code}", tags=["Redirect"])
def redirect_to_target(short_code: str, db: Session = Depends(get_db)):
    db_url = url_service.get_url_by_code(db=db, short_code=short_code)
    if not db_url:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="لینک مورد نظر یافت نشد",
        )

    url_service.increment_clicks(db=db, db_url=db_url)
    return RedirectResponse(
        url=db_url.target_url,
        status_code=status.HTTP_307_TEMPORARY_REDIRECT,
    )
