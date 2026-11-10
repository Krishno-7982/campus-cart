from app.db import SessionLocal
from app.models import Category, Condition, Listing, Status, User

# title, description, price, original_price, age_months, condition, category, status
SAMPLES = [
    ("Dell Inspiron Laptop i5", "8GB RAM, 512GB SSD, battery lasts 4 hours.",
     28000, 55000, 24, Condition.good, "Electronics", Status.available),
    ("Engineering Mathematics Textbook", "Clean copy, no highlighting.",
     250, 600, 12, Condition.like_new, "Books", Status.available),
    ("Hercules Cycle", "Geared cycle, new tyres, small scratches on the frame.",
     3500, 9000, 30, Condition.fair, "Cycles", Status.available),
    ("Study Table with Drawer", "Sturdy wooden table, easy to carry.",
     1200, 3000, 18, Condition.good, "Furniture", Status.available),
    ("Table Lamp", "LED lamp with 3 brightness levels.",
     300, 700, 6, Condition.like_new, "Hostel Essentials", Status.available),
    ("Casio Scientific Calculator", "Already sold, used to test the status filter.",
     500, 1000, 20, Condition.good, "Electronics", Status.sold),
]


def seed_listings():
    db = SessionLocal()
    try:
        seller = db.query(User).first()
        if not seller:
            print("Register a user first.")
            return

        for title, desc, price, orig, age, cond, cat_name, status in SAMPLES:
            if db.query(Listing).filter_by(title=title).first():
                continue  # skip duplicates if you run it twice
            category = db.query(Category).filter_by(name=cat_name).first()
            db.add(Listing(
                seller_id=seller.id, category_id=category.id,
                title=title, description=desc, price=price,
                original_price=orig, age_months=age,
                condition=cond, status=status,
            ))
        db.commit()
        print("Sample listings added.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_listings()