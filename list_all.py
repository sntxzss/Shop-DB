from sqlalchemy.orm import Session
from db import engine
from models import Movie

if __name__ == "__main__":
    with Session(engine) as session:
        movies = session.query(Movie).all()
        if movies:
            for movie in movies:
                print(movie)
        else:
            print("No movies found")
