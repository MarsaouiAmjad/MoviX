from sqlalchemy.orm import Session
from . import models, schemas

def get_movies(db: Session, limit: int = 10):
    return db.query(models.Movie).limit(limit).all()

def create_movie(db: Session, movie: schemas.MovieCreate):
    db_movie = models.Movie(**movie.dict())
    db.add(db_movie)
    db.commit()
    db.refresh(db_movie)
    return db_movie
