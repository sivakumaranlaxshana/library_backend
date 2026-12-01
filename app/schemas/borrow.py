from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import date


# Create Borrow
class BorrowCreate(BaseModel):
    book_id: int = Field(
        gt=0
    )

    member_id: int = Field(
        gt=0
    )

    borrow_date: date

    return_date: Optional[date] = None


# Update Borrow
class BorrowUpdate(BaseModel):
    book_id: Optional[int] = Field(
        default=None,
        gt=0
    )

    member_id: Optional[int] = Field(
        default=None,
        gt=0
    )

    borrow_date: Optional[date] = None

    return_date: Optional[date] = None


# Borrow Response
class BorrowResponse(BaseModel):
    id: int
    book_id: int
    member_id: int
    borrow_date: date
    return_date: Optional[date]

    model_config = ConfigDict(
        from_attributes=True
    )