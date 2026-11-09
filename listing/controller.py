from sqlalchemy.orm import Session

from app.models import Category, Listing, User
from listing.dtos import ListingCreate

from fastapi import HTTPException, status


def get_categories(current_user, db: Session):
    categories = db.query(Category).all()
    if not categories:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No categories found.",
        )
    return categories

def create_listing(current_user: User, db: Session, body:ListingCreate):

    category = db.query(Category).filter(Category.id == body.category_id).first()
    if not category:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Category not found.",
        )


    new_listing = Listing(
        title=body.title,
        description=body.description,
        price=body.price,
        condition=body.condition,
        original_price=body.original_price,
        age_months=body.age_months,
        category_id=body.category_id,
        seller_id=current_user.id,
    )
    db.add(new_listing)
    db.commit()
    db.refresh(new_listing)
    return new_listing