import enum
from datetime import datetime, timezone

from sqlalchemy import (
    Column, Integer, String, Text, Enum, DateTime, ForeignKey, Boolean, UniqueConstraint
)
from sqlalchemy.orm import relationship

from app.db import Base


def utcnow():
    return datetime.now(timezone.utc)


class Condition(str, enum.Enum):
    new = "new"
    like_new = "like_new"
    good = "good"
    fair = "fair"


class Status(str, enum.Enum):
    available = "available"
    sold = "sold"


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True)
    name = Column(String(100), nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)
    phone = Column(String(15))
    hostel = Column(String(50))
    created_at = Column(DateTime(timezone=True), default=utcnow)
    is_verified = Column(Boolean, nullable=False, default=False, server_default="false")
    listings = relationship("Listing", back_populates="seller")
    

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True)
    name = Column(String(50), unique=True, nullable=False)

    listings = relationship("Listing", back_populates="category")


class Listing(Base):
    __tablename__ = "listings"

    id = Column(Integer, primary_key=True)
    seller_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    category_id = Column(Integer, ForeignKey("categories.id"), nullable=False, index=True)

    title = Column(String(150), nullable=False, index=True)
    description = Column(Text, nullable=False)
    price = Column(Integer, nullable=False)            # in rupees
    condition = Column(Enum(Condition), nullable=False)
    status = Column(Enum(Status), default=Status.available, nullable=False)

    # optional, but useful as training data for the price model later
    original_price = Column(Integer)
    age_months = Column(Integer)

    created_at = Column(DateTime(timezone=True), default=utcnow)
    updated_at = Column(DateTime(timezone=True), default=utcnow, onupdate=utcnow)

    seller = relationship("User", back_populates="listings")
    category = relationship("Category", back_populates="listings")
    images = relationship(
        "ListingImage",
        back_populates="listing",
        cascade="all, delete-orphan",
    )


class ListingImage(Base):
    __tablename__ = "listing_images"

    id = Column(Integer, primary_key=True)
    listing_id = Column(Integer, ForeignKey("listings.id"), nullable=False, index=True)
    image_url = Column(String(500), nullable=False)

    listing = relationship("Listing", back_populates="images")

class Report(Base):
    __tablename__ = "reports"
    __table_args__ = (
        UniqueConstraint("listing_id", "reporter_id", name="uq_report_listing_reporter"),
    )

    id = Column(Integer, primary_key=True)
    listing_id = Column(Integer, ForeignKey("listings.id", ondelete="CASCADE"), nullable=False, index=True)
    reporter_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    reason = Column(String(300), nullable=False)
    created_at = Column(DateTime(timezone=True), default=utcnow)

