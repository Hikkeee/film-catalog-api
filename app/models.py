from sqlalchemy import CheckConstraint, Integer, String, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Movie(Base):
    __tablename__ = "movies"
    __table_args__ = (
        UniqueConstraint("title", "release_year", name="uq_movies_title_year"),
        CheckConstraint("length(trim(title)) > 0", name="ck_movies_title_not_blank"),
        CheckConstraint("release_year BETWEEN 1888 AND 2100", name="ck_movies_year_range"),
        CheckConstraint("rating BETWEEN 0 AND 10", name="ck_movies_rating_range"),
    )

    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    title: Mapped[str] = mapped_column(String(200), nullable=False, index=True)
    genre: Mapped[str] = mapped_column(String(80), nullable=False, index=True)
    release_year: Mapped[int] = mapped_column(Integer, nullable=False, index=True)
    rating: Mapped[int] = mapped_column(Integer, nullable=False, default=0)

