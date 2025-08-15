from sqlalchemy.orm import Session
from . import database, crud, schemas

db: Session = database.SessionLocal()

sample_movies = [
    schemas.MovieCreate(
        title="Inception",
        release_date="2010-07-16",
        description="A thief who steals corporate secrets...",
        poster_url="https://image.tmdb.org/t/p/w500/qmDpIHrmpJINaRKAfWQfftjCdyi.jpg",
        genres="Action,Sci-Fi,Thriller",
        cast="Leonardo DiCaprio,Joseph Gordon-Levitt,Elliot Page",
        keywords="dream,mind-bending,heist"
    ),
    schemas.MovieCreate(
        title="The Matrix",
        release_date="1999-03-31",
        description="A computer hacker learns from mysterious rebels...",
        poster_url="https://image.tmdb.org/t/p/w500/f89U3ADr1oiB1s9GkdPOEpXUk5H.jpg",
        genres="Action,Sci-Fi",
        cast="Keanu Reeves,Laurence Fishburne,Carrie-Anne Moss",
        keywords="matrix,simulation,cyberpunk"
    ),
]

for movie in sample_movies:
    crud.create_movie(db, movie)

print("✅ Sample movies added!")
