from sqlalchemy.orm import Session
from app.db import get_db
from app.models import Category

from fastapi import HTTPException, status


def get_categories(current_user, db: Session):
    categories = db.query(Category).all()
    if not categories:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="No categories found.",
        )
    return categories
