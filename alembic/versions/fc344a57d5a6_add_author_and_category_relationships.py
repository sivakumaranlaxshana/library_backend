"""add author and category relationships

Revision ID: fc344a57d5a6
Revises:
Create Date: 2026-09-17 18:28:07.347441

"""

from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa


revision: str = "fc344a57d5a6"
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:

    # Add author_id
    op.add_column(
        "books",
        sa.Column(
            "author_id",
            sa.Integer(),
            nullable=True
        )
    )

    # Add category_id
    op.add_column(
        "books",
        sa.Column(
            "category_id",
            sa.Integer(),
            nullable=True
        )
    )

    # Change title length
    op.alter_column(
        "books",
        "title",
        existing_type=sa.String(length=100),
        type_=sa.String(length=200),
        existing_nullable=False
    )

    # Create foreign key for author
    op.create_foreign_key(
        "fk_books_author_id",
        "books",
        "authors",
        ["author_id"],
        ["id"]
    )

    # Create foreign key for category
    op.create_foreign_key(
        "fk_books_category_id",
        "books",
        "categories",
        ["category_id"],
        ["id"]
    )


def downgrade() -> None:

    op.drop_constraint(
        "fk_books_category_id",
        "books",
        type_="foreignkey"
    )

    op.drop_constraint(
        "fk_books_author_id",
        "books",
        type_="foreignkey"
    )

    op.drop_column(
        "books",
        "category_id"
    )

    op.drop_column(
        "books",
        "author_id"
    )

    op.alter_column(
        "books",
        "title",
        existing_type=sa.String(length=200),
        type_=sa.String(length=100),
        existing_nullable=False
    )