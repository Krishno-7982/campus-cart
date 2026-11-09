from pydantic import BaseModel, EmailStr, Field, ConfigDict

class UserSchema(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8)
    phone: str | None = None
    hostel: str | None = None

class UserResponseSchema(BaseModel):
    id: int
    name: str
    email: EmailStr
    phone: str | None = None
    hostel: str | None = None

    model_config = ConfigDict(from_attributes=True)

class LoginSchema(BaseModel):
    email: EmailStr
    password: str