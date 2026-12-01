from sqlalchemy import Integer, Date
from sqlalchemy.orm import Mapped, mapped_column
from datetime import date

from app.database import Base


class Borrow(Base):
    __tablename__ = "borrows"

    id: Mapped[int] = mapped_column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    book_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    member_id: Mapped[int] = mapped_column(
        Integer,
        nullable=False
    )

    borrow_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    return_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )