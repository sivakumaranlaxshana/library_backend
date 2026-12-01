from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db

from app.models.borrow import Borrow

from app.schemas.borrow import (
    BorrowCreate,
    BorrowUpdate,
    BorrowResponse
)


router = APIRouter(
    prefix="/borrows",
    tags=["Borrows"]
)


# GET ALL BORROWS
@router.get("/", response_model=list[BorrowResponse])
def get_borrows(
    db: Session = Depends(get_db)
):
    statement = select(Borrow)

    borrows = db.scalars(statement).all()

    return borrows


# GET BORROW BY ID
@router.get("/{borrow_id}", response_model=BorrowResponse)
def get_borrow(
    borrow_id: int,
    db: Session = Depends(get_db)
):
    borrow = db.get(Borrow, borrow_id)

    if not borrow:
        raise HTTPException(
            status_code=404,
            detail="Borrow record not found"
        )

    return borrow


# CREATE BORROW
@router.post(
    "/",
    response_model=BorrowResponse,
    status_code=status.HTTP_201_CREATED
)
def create_borrow(
    borrow_data: BorrowCreate,
    db: Session = Depends(get_db)
):
    new_borrow = Borrow(
        **borrow_data.model_dump()
    )

    db.add(new_borrow)
    db.commit()
    db.refresh(new_borrow)

    return new_borrow


# UPDATE BORROW
@router.put(
    "/{borrow_id}",
    response_model=BorrowResponse
)
def update_borrow(
    borrow_id: int,
    borrow_data: BorrowUpdate,
    db: Session = Depends(get_db)
):
    borrow = db.get(Borrow, borrow_id)

    if not borrow:
        raise HTTPException(
            status_code=404,
            detail="Borrow record not found"
        )

    update_data = borrow_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(borrow, key, value)

    db.commit()
    db.refresh(borrow)

    return borrow


# DELETE BORROW
@router.delete("/{borrow_id}")
def delete_borrow(
    borrow_id: int,
    db: Session = Depends(get_db)
):
    borrow = db.get(Borrow, borrow_id)

    if not borrow:
        raise HTTPException(
            status_code=404,
            detail="Borrow record not found"
        )

    db.delete(borrow)
    db.commit()

    return {
        "message": "Borrow record deleted successfully"
    }