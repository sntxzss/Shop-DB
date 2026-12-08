from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase

DATABASE_URL = "postgresql://postgres:postgres@localhost:5432/orm_lab"

engine = create_engine(DATABASE_URL, echo=True)


class Base(DeclarativeBase):
    pass


