from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from .database import get_db
from .models import Movie
from .schemas import MovieCreate, MovieRead, MovieUpdate

app = FastAPI(title="Film Catalog API", version="1.0.0")
DbSession = Annotated[Session, Depends(get_db)]


@app.get("/movies", response_model=list[MovieRead])
def list_movies(
    db: DbSession,
    genre: str | None = None,
    min_rating: int | None = Query(default=None, ge=0, le=10),
    year_from: int | None = Query(default=None, ge=1888, le=2100),
    year_to: int | None = Query(default=None, ge=1888, le=2100),
    sort_by: str = Query(default="title", pattern="^(title|release_year|rating)$"),
    order: str = Query(default="asc", pattern="^(asc|desc)$"),
):
    statement = select(Movie)
    if genre:
        statement = statement.where(Movie.genre.ilike(genre))
    if min_rating is not None:
        statement = statement.where(Movie.rating >= min_rating)
    if year_from is not None:
        statement = statement.where(Movie.release_year >= year_from)
    if year_to is not None:
        statement = statement.where(Movie.release_year <= year_to)

    column = {"title": Movie.title, "release_year": Movie.release_year, "rating": Movie.rating}[sort_by]
    statement = statement.order_by(column.desc() if order == "desc" else column.asc())
    return db.scalars(statement).all()


@app.get("/movies/{movie_id}", response_model=MovieRead)
def get_movie(movie_id: int, db: DbSession):
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    return movie


@app.post("/movies", response_model=MovieRead, status_code=status.HTTP_201_CREATED)
def create_movie(payload: MovieCreate, db: DbSession):
    movie = Movie(**payload.model_dump())
    db.add(movie)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Фильм с таким названием и годом уже есть") from exc
    db.refresh(movie)
    return movie


@app.put("/movies/{movie_id}", response_model=MovieRead)
def update_movie(movie_id: int, payload: MovieUpdate, db: DbSession):
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    for field, value in payload.model_dump().items():
        setattr(movie, field, value)
    try:
        db.commit()
    except IntegrityError as exc:
        db.rollback()
        raise HTTPException(status_code=409, detail="Фильм с таким названием и годом уже есть") from exc
    db.refresh(movie)
    return movie


@app.delete("/movies/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: int, db: DbSession):
    movie = db.get(Movie, movie_id)
    if movie is None:
        raise HTTPException(status_code=404, detail="Фильм не найден")
    db.delete(movie)
    db.commit()

