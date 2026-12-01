from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db
from app.models.author import Author
from app.schemas.author import AuthorCreate, AuthorUpdate, AuthorResponse


router = APIRouter(
    prefix="/authors",
    tags=["Authors"]
)


# GET ALL
@router.get("/", response_model=list[AuthorResponse])
def get_authors(
    db: Session = Depends(get_db)
):
    statement = select(Author)
    authors = db.scalars(statement).all()

    return authors


# GET BY ID
@router.get("/{author_id}", response_model=AuthorResponse)
def get_author(
    author_id: int,
    db: Session = Depends(get_db)
):
    author = db.get(Author, author_id)

    if not author:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    return author


# CREATE
@router.post(
    "/",
    response_model=AuthorResponse,
    status_code=status.HTTP_201_CREATED
)
def create_author(
    author_data: AuthorCreate,
    db: Session = Depends(get_db)
):
    new_author = Author(**author_data.model_dump())

    db.add(new_author)
    db.commit()
    db.refresh(new_author)

    return new_author


# UPDATE
@router.put(
    "/{author_id}",
    response_model=AuthorResponse
)
def update_author(
    author_id: int,
    author_data: AuthorUpdate,
    db: Session = Depends(get_db)
):
    author = db.get(Author, author_id)

    if not author:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    update_data = author_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(author, key, value)

    db.commit()
    db.refresh(author)

    return author


# DELETE
@router.delete("/{author_id}")
def delete_author(
    author_id: int,
    db: Session = Depends(get_db)
):
    author = db.get(Author, author_id)

    if not author:
        raise HTTPException(
            status_code=404,
            detail="Author not found"
        )

    db.delete(author)
    db.commit()

    return {
        "message": "Author deleted successfully"
    }