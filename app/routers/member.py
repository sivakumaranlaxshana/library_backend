from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.database import get_db

from app.models.member import Member

from app.schemas.member import (
    MemberCreate,
    MemberUpdate,
    MemberResponse
)


router = APIRouter(
    prefix="/members",
    tags=["Members"]
)


# GET ALL MEMBERS
@router.get("/", response_model=list[MemberResponse])
def get_members(
    db: Session = Depends(get_db)
):
    statement = select(Member)

    members = db.scalars(statement).all()

    return members


# GET MEMBER BY ID
@router.get("/{member_id}", response_model=MemberResponse)
def get_member(
    member_id: int,
    db: Session = Depends(get_db)
):
    member = db.get(Member, member_id)

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    return member


# CREATE MEMBER
@router.post(
    "/",
    response_model=MemberResponse,
    status_code=status.HTTP_201_CREATED
)
def create_member(
    member_data: MemberCreate,
    db: Session = Depends(get_db)
):
    new_member = Member(
        **member_data.model_dump()
    )

    db.add(new_member)
    db.commit()
    db.refresh(new_member)

    return new_member


# UPDATE MEMBER
@router.put(
    "/{member_id}",
    response_model=MemberResponse
)
def update_member(
    member_id: int,
    member_data: MemberUpdate,
    db: Session = Depends(get_db)
):
    member = db.get(Member, member_id)

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    update_data = member_data.model_dump(
        exclude_unset=True
    )

    for key, value in update_data.items():
        setattr(member, key, value)

    db.commit()
    db.refresh(member)

    return member


# DELETE MEMBER
@router.delete("/{member_id}")
def delete_member(
    member_id: int,
    db: Session = Depends(get_db)
):
    member = db.get(Member, member_id)

    if not member:
        raise HTTPException(
            status_code=404,
            detail="Member not found"
        )

    db.delete(member)
    db.commit()

    return {
        "message": "Member deleted successfully"
    }