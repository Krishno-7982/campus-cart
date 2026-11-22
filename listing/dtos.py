from datetime import datetime
from pydantic import BaseModel, Field, ConfigDict
from app.models import Condition, Status


class CategoryOut(BaseModel):
    id: int
    name: str
    model_config = ConfigDict(from_attributes=True)


class SellerOut(BaseModel):
    id: int
    name: str
    hostel: str | None = None
    phone: str | None = None
    model_config = ConfigDict(from_attributes=True)


class ListingCreate(BaseModel):
    title: str = Field(min_length=1, max_length=150)
    description: str = Field(min_length=1)
    price: int = Field(gt=0)
    category_id: int
    condition: Condition
    original_price: int | None = Field(default=None, gt=0)
    age_months: int | None = Field(default=None, ge=0)

class ImageOut(BaseModel):
    id: int
    image_url: str
    model_config =  ConfigDict(from_attributes=True)


class ListingOut(BaseModel):
    id: int
    title: str
    description: str
    price: int
    condition: Condition
    status: Status
    original_price: int | None = None
    age_months: int | None = None
    created_at: datetime
    seller: SellerOut
    category: CategoryOut
    model_config = ConfigDict(from_attributes=True)
    images: list[ImageOut] = []

class ListingUpdate(BaseModel):
    title: str | None = Field(default=None, min_length=1, max_length=150)
    description: str | None = Field(default=None, min_length=1)
    price: int | None = Field(default=None, gt=0)
    category_id: int | None = None
    condition: Condition | None = None
    original_price: int | None = Field(default=None, gt=0)
    age_months: int | None = Field(default=None, ge=0)



class ReportCreate(BaseModel):
    reason: str = Field(min_length=3, max_length=300)