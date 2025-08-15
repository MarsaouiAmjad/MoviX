from pydantic import BaseModel
from datetime import date

class Movie(BaseModel):
    id: int
    title: str
    release_date: date  # keep as date
    description: str
    poster_url: str
    genres: str
    cast: str
    keywords: str

    model_config = {
        "from_attributes": True  # replaces orm_mode for Pydantic v2
    }

class MovieCreate(BaseModel):
    title: str
    release_date: date
    description: str
    poster_url: str
    genres: str
    cast: str
    keywords: str
