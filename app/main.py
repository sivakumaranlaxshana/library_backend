from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.database import Base, engine

# Import models
from app.models.book import Book
from app.models.author import Author
from app.models.category import Category
from app.models.member import Member
from app.models.borrow import Borrow
from app.models.user import User
# Import routers
from app.routers import book
from app.routers import author
from app.routers import category
from app.routers import member
from app.routers import borrow
from app.routers import auth

# Create database tables
Base.metadata.create_all(bind=engine)


# Create FastAPI app
app = FastAPI(
    title="Library Management API",
    description="Library Management API using FastAPI, MySQL and SQLAlchemy",
    version="1.0.0"
)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(book.router)
app.include_router(author.router)
app.include_router(category.router)
app.include_router(member.router)
app.include_router(borrow.router)
app.include_router(auth.router)

# Home
@app.get("/")
def home():
    return {
        "message": "Library API is running"
    }