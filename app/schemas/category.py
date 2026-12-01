from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


# Create Category
class CategoryCreate(BaseModel):
    name: str = Field(
        min_length=1,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )


# Update Category
class CategoryUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        min_length=1,
        max_length=100
    )

    description: Optional[str] = Field(
        default=None,
        max_length=500
    )


# Category Response
class CategoryResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]

    model_config = ConfigDict(
        from_attributes=True
    )