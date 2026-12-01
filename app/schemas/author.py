from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


# Create Author
class AuthorCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100
    )

    bio: Optional[str] = Field(
        default=None,
        max_length=500
    )


# Update Author
class AuthorUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    bio: Optional[str] = Field(
        default=None,
        max_length=500
    )


# Author Response
class AuthorResponse(BaseModel):
    id: int
    name: str
    bio: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )