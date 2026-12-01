from datetime import datetime
from pydantic import BaseModel, ConfigDict, HttpUrl


class URLCreate(BaseModel):
    target_url: HttpUrl


class URLInfo(BaseModel):
    target_url: str
    short_code: str
    short_url: str
    clicks: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)