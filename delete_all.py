from sqlalchemy.orm import Session
from db import engine
from models import Movie

if __name__ == "__main__":
    with Session(engine) as session:
        session.query(Movie).delete()
        session.commit()
        print("All movies deleted")
