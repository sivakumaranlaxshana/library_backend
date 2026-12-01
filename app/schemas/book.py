from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


# Create Book
class BookCreate(BaseModel):
    title: str = Field(
        min_length=2,
        max_length=100
    )

    price: float = Field(
        gt=0
    )

    author_id: int

    category_id: int

    available: bool = True


# Update Book
class BookUpdate(BaseModel):
    title: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    price: Optional[float] = Field(
        default=None,
        gt=0
    )

    author_id: Optional[int] = None

    category_id: Optional[int] = None

    available: Optional[bool] = None


# Book Response
class BookResponse(BaseModel):
    id: int
    title: str
    price: float
    author_id: Optional[int] = None
    category_id: Optional[int] = None
    available: bool

    model_config = ConfigDict(
        from_attributes=True
    )