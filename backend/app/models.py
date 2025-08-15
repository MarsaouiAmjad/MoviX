from sqlalchemy import Column, Integer, String, Date
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class Movie(Base):
    __tablename__ = "movies"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    release_date = Column(Date, nullable=False)
    description = Column(String, nullable=False)
    poster_url = Column(String, nullable=False)
    genres = Column(String, nullable=False)
    cast = Column(String, nullable=False)
    keywords = Column(String, nullable=False)
