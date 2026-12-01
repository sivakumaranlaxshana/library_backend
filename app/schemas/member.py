from pydantic import BaseModel, Field, ConfigDict
from typing import Optional


# Create Member
class MemberCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=100
    )

    email: str = Field(
        min_length=5,
        max_length=100
    )

    phone: str = Field(
        min_length=10,
        max_length=20
    )

    active: bool = True


# Update Member
class MemberUpdate(BaseModel):
    name: Optional[str] = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    email: Optional[str] = Field(
        default=None,
        min_length=5,
        max_length=100
    )

    phone: Optional[str] = Field(
        default=None,
        min_length=10,
        max_length=20
    )

    active: Optional[bool] = None


# Member Response
class MemberResponse(BaseModel):
    id: int
    name: str
    email: str
    phone: str
    active: bool

    model_config = ConfigDict(
        from_attributes=True
    )