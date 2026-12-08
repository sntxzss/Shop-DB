from sqlalchemy.orm import Session
from db import engine
from models import Movie


def add_movie(session: Session, title: str, year: int, rating: float | None = None):
    movie = Movie(title=title, year=year, rating=rating)
    session.add(movie)
    session.commit()
    return movie


if __name__ == "__main__":
    with Session(engine) as session:
        if session.get(Movie, 1) is None:
            movie1 = add_movie(session, "The Shawshank Redemption", 1994, 9.3)
            print(f"Added: {movie1.title} (ID: {movie1.id})")

            movie2 = add_movie(session, "The Godfather", 1972, 9.2)
            print(f"Added: {movie2.title} (ID: {movie2.id})")

            movie3 = add_movie(session, "The Dark Knight", 2008, 9.0)
            print(f"Added: {movie3.title} (ID: {movie3.id})")
        else:
            print("Movies already exist in the database")
