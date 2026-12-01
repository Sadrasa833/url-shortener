import secrets
import string
from sqlalchemy.orm import Session
from app.models.url import URLItem

ALPHABET = string.ascii_letters + string.digits


def generate_short_code(length: int = 6) -> str:
    return "".join(secrets.choice(ALPHABET) for _ in range(length))


def create_short_url(db: Session, target_url: str) -> URLItem:
    short_code = generate_short_code()
    while db.query(URLItem).filter(URLItem.short_code == short_code).first():
        short_code = generate_short_code()

    db_url = URLItem(target_url=str(target_url), short_code=short_code)
    db.add(db_url)
    db.commit()
    db.refresh(db_url)
    return db_url


def get_url_by_code(db: Session, short_code: str) -> URLItem | None:
    return db.query(URLItem).filter(URLItem.short_code == short_code).first()


def increment_clicks(db: Session, db_url: URLItem) -> URLItem:
    db_url.clicks += 1
    db.commit()
    db.refresh(db_url)
    return db_url