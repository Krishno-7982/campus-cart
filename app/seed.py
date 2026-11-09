from app.db import SessionLocal
from app.models import Category

DEFAULT_CATEGORIES = ["Books", "Electronics", "Furniture", "Cycles", "Hostel Essentials", "Others"]


def seed_categories():
    db = SessionLocal()
    try:
        for category_name in DEFAULT_CATEGORIES:
            existing_category = db.query(Category).filter_by(name=category_name).first()
            if not existing_category:
                db.add(Category(name=category_name))
        db.commit()
    finally:
        db.close()