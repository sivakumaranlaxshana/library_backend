from sqlalchemy import String, Float, Boolean, ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(
        primary_key=True
    )

    title: Mapped[str] = mapped_column(
        String(200),
        nullable=False
    )

    price: Mapped[float] = mapped_column(
        Float,
        nullable=False
    )

    available: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    author_id: Mapped[int] = mapped_column(
        ForeignKey("authors.id")
    )

    category_id: Mapped[int] = mapped_column(
        ForeignKey("categories.id")
    )

    author = relationship(
        "Author",
        back_populates="books"
    )

    category = relationship(
        "Category",
        back_populates="books"
    )