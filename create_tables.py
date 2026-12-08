from db import engine, Base
from models import Movie

if __name__ == "__main__":
    Base.metadata.create_all(engine)
