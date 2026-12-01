from sqlalchemy import select

from app.database import SessionLocal
from app.models.user import User
from app.auth.security import hash_password


def create_users():
    db = SessionLocal()

    try:
        # =================================
        # CREATE NEW ADMIN
        # =================================

        admin_statement = select(User).where(
            User.username == "library_admin"
        )

        existing_admin = db.scalars(
            admin_statement
        ).first()

        if existing_admin:
            print("Admin already exists!")

        else:
            admin = User(
                username="library_admin",
                email="admin@library.com",
                full_name="Library Administrator",
                hashed_password=hash_password("Admin@123"),
                role="Admin",
                active=True,
            )

            db.add(admin)

            print("New Admin created successfully!")

        # =================================
        # CREATE NEW LIBRARIAN
        # =================================

        librarian_statement = select(User).where(
            User.username == "library_librarian"
        )

        existing_librarian = db.scalars(
            librarian_statement
        ).first()

        if existing_librarian:
            print("Librarian already exists!")

        else:
            librarian = User(
                username="library_librarian",
                email="librarian@library.com",
                full_name="Library Librarian",
                hashed_password=hash_password("Librarian@123"),
                role="Librarian",
                active=True,
            )

            db.add(librarian)

            print("New Librarian created successfully!")

        # =================================
        # SAVE
        # =================================

        db.commit()

        print()
        print("User creation completed!")

    except Exception as error:
        db.rollback()
        print("Error:", error)

    finally:
        db.close()


if __name__ == "__main__":
    create_users()