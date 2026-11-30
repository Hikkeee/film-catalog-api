from pydantic import BaseModel, ConfigDict, Field


class MovieBase(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    genre: str = Field(min_length=1, max_length=80)
    release_year: int = Field(ge=1888, le=2100)
    rating: int = Field(ge=0, le=10)


class MovieCreate(MovieBase):
    pass


class MovieUpdate(MovieBase):
    pass


class MovieRead(MovieBase):
    model_config = ConfigDict(from_attributes=True)
    id: int

