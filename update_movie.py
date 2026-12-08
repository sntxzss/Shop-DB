from sqlalchemy.orm import Session
from db import engine
from models import Movie

if __name__ == "__main__":
    with Session(engine) as session:
        movie_id = input("Enter movie ID to update: ")
        try:
            movie_id = int(movie_id)
            movie = session.get(Movie, movie_id)
            if movie:
                print(f"Current: {movie}")
                watched = input("Mark as watched? (y/n): ")
                if watched.lower() == 'y':
                    movie.watched = True
                    session.commit()
                    print("Updated successfully")
            else:
                print("Фільм не знайдено")
        except ValueError:
            print("Invalid ID format")
