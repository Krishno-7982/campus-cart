from sqlalchemy.orm import Session, joinedload, selectinload

from app.models import Category, Condition, Listing, User, Status, Report
from listing.dtos import ListingCreate, ListingUpdate, ReportCreate

from fastapi import HTTPException, status, UploadFile
from app.models import ListingImage
from app.storage import save_image


def get_categories(current_user, db: Session):
    return db.query(Category).all()



def create_listing(current_user: User, db: Session, body:ListingCreate):
    if not current_user.is_verified:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Please verify your email before posting listings.",
    )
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

def get_listings(
    db: Session,
    q: str | None,
    category_id: int | None,
    min_price: int | None,
    max_price: int | None,
    condition: Condition | None,
    skip: int,
    limit: int,
):
    query = db.query(Listing).options(
            joinedload(Listing.seller),
            joinedload(Listing.category),
            selectinload(Listing.images),
        ).filter(Listing.status == Status.available)

    if q:
        query = query.filter(Listing.title.ilike(f"%{q}%"))

    if category_id:
        query = query.filter(Listing.category_id == category_id)

    if min_price is not None:
        query = query.filter(Listing.price >= min_price)

    if max_price is not None:
        query = query.filter(Listing.price <= max_price)

    if condition:
        query = query.filter(Listing.condition == condition)

    listings = (
        query.order_by(Listing.created_at.desc())
        .offset(skip)
        .limit(limit)
        .all()
    )
    return listings


def get_my_listings(current_user: User, db: Session):
    listings = (
        db.query(Listing).options(
            joinedload(Listing.seller),
            joinedload(Listing.category),
            selectinload(Listing.images),
        ).filter(Listing.seller_id == current_user.id)
        .order_by(Listing.created_at.desc())
        .all()
    )
    return listings

def get_listing(listing_id: int, db: Session):
    listing = db.query(Listing).options(
            joinedload(Listing.seller),
            joinedload(Listing.category),
            selectinload(Listing.images),
            ).filter(Listing.id == listing_id).first()
    if not listing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Listing not found.",
        )
    return listing

def mark_sold(listing_id: int, current_user: User, db : Session):
    listing = get_owned_listing(listing_id, current_user, db)
    listing.status = Status.sold
    db.commit()
    db.refresh(listing)
    return listing


def get_owned_listing(listing_id: int, current_user: User, db: Session):
    listing = db.query(Listing).filter(Listing.id == listing_id).first()
    if not listing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Listing not found",
        )
    if listing.seller_id != current_user.id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="You can only modify your own listing!",
        )
    return listing

def delete_listing(listing_id: int, current_user: User, db: Session):
    listing = get_owned_listing(listing_id, current_user, db)
    db.delete(listing)
    db.commit()


def update_listing(listing_id: int, body: ListingUpdate, current_user: User, db: Session):
    listing = get_owned_listing(listing_id, current_user, db)
    data = body.model_dump(exclude_unset=True)

    if "category_id" in data:
        category = db.query(Category).filter(Category.id == data["category_id"]).first()
        if not category:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Category not found.",
            )

    for field, value in data.items():
        setattr(listing, field, value)

    db.commit()
    db.refresh(listing)
    return listing




def add_listing_image(listing_id: int, file: UploadFile, current_user: User, db: Session):
    listing = get_owned_listing(listing_id, current_user, db)

    if len(listing.images) >= 5:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Maximum 5 images per listing.",
        )

    url = save_image(file)
    
    new_image = ListingImage(listing_id=listing.id, image_url=url)
    db.add(new_image)
    db.commit()
    db.refresh(listing)
    return listing


def report_listing(listing_id: int, body: ReportCreate, current_user: User, db: Session):
    listing = db.query(Listing).filter(Listing.id == listing_id).first()
    if not listing:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Listing not found.",
        )

    if listing.seller_id == current_user.id:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="You can't report your own listing.",
        )

    already = (
        db.query(Report)
        .filter(Report.listing_id == listing_id, Report.reporter_id == current_user.id)
        .first()
    )
    if already:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="You already reported this listing.",
        )

    db.add(Report(listing_id=listing.id, reporter_id=current_user.id, reason=body.reason))
    db.commit()
    return {"message": "Report submitted"}
