from pydantic import BaseModel, EmailStr, Field


class UserCreate(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)
    # TODO: add extra password rules (uppercase, digit, etc.)
    # NOTE: no "role" field here on purpose. Users must not choose their own role.


class UserOut(BaseModel):
    id: int
    name: str
    email: EmailStr
    role: str
    # NOTE: never add password_hash here

    model_config = {"from_attributes": True}


class UserUpdate(BaseModel):
    # Only fields a normal user is allowed to change.
    name: str | None = Field(default=None, min_length=1, max_length=100)
    # TODO: decide if email can be changed (needs duplicate check)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
