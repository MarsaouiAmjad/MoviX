from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from .. import database, crud, schemas

router = APIRouter()

def get_db():
    db = database.SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get("/", response_model=list[schemas.Movie])
def read_movies(limit: int = 10, db: Session = Depends(get_db)):
    return crud.get_movies(db, limit=limit)
