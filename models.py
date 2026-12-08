from sqlalchemy import String, Integer, Float, Boolean
from sqlalchemy.orm import Mapped, mapped_column
from db import Base


class Movie(Base):
    __tablename__ = "orm_movies"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(200), unique=True)
    year: Mapped[int]
    rating: Mapped[float | None] = None
    watched: Mapped[bool] = mapped_column(default=False)

    def __repr__(self):
        return f"<Movie(id={self.id}, title='{self.title}', year={self.year}, rating={self.rating}, watched={self.watched})>"
