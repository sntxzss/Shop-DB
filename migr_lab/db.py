from sqlalchemy import create_engine, text
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/migr_lab"

engine = create_engine(DATABASE_URL, echo=False)


class Base(DeclarativeBase):
    pass


if __name__ == "__main__":
    print("Database configured successfully")
