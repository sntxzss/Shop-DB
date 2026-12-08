from db import engine, Base
from models import Movie

Base.metadata.create_all(engine)
print("Tables created successfully")
