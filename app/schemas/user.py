from datetime import datetime

from pydantic import BaseModel, EmailStr, Field, ConfigDict


class UserBase(BaseModel):
    username: str = Field(min_length=3, max_length=50, pattern=r"^[a-zA-Z0-9_]+$")
    email: EmailStr
    full_name: str | None = Field(default=None, max_length=120)
    bio: str | None = Field(default=None, max_length=500)
    

class UserCreate(UserBase):
    password: str = Field(min_length=8, max_length=128)
    
class UserUpdate(BaseModel):
    """ All field optional-— only provided fields are updated. """
    full_name: str | None = Field(default=None, max_length=120)
    bio: str | None = Field(default=None, max_length=500)
    password: str | None = Field(default=None, min_length=8, max_length=128)
    
class UserPublic(BaseModel):
    """What we expose about a user (never the password hash)."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    username: str
    email: EmailStr
    full_name: str | None
    bio: str | None
    is_active: bool
    created_at: datetime
