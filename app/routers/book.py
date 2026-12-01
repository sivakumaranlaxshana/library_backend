from fastapi import (
    APIRouter,
    Depends,
    HTTPException,
    status
)

from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db

from app.models.book import Book
from app.models.user import User

from app.schemas.book import (
    BookCreate,
    BookUpdate,
    BookResponse
)

from app.auth.security import (
    get_current_user,
    require_admin,
    require_librarian
)


router = APIRouter(
    prefix="/books",
    tags=["Books"]
)


# GET ALL BOOKS
@router.get(
    "/",
    response_model=list[BookResponse]
)
def get_books(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    statement = select(Book)

    books = db.scalars(statement).all()

    return books


# GET BOOK BY ID
@router.get(
    "/{book_id}",
    response_model=BookResponse
)
def get_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    book = db.get(Book, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    return book


# CREATE BOOK
@router.post(
    "/",
    response_model=BookResponse,
    status_code=status.HTTP_201_CREATED
)
def create_book(
    book_data: BookCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_librarian)
):
    new_book = Book(
        **book_data.model_dump()
    )

    db.add(new_book)
    db.commit()
    db.refresh(new_book)

    return new_book


# UPDATE BOOK
@router.put(
    "/{book_id}",
    response_model=BookResponse
)
def update_book(
    book_id: int,
    book_data: BookUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_librarian)
):
    book = db.get(Book, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    update_data = book_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(book, key, value)

    db.commit()
    db.refresh(book)

    return book


# DELETE BOOK
@router.delete(
    "/{book_id}"
)
def delete_book(
    book_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(require_admin)
):
    book = db.get(Book, book_id)

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Book not found"
        )

    db.delete(book)
    db.commit()

    return {
        "message": "Book deleted successfully"
    }