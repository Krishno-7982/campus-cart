from fastapi import APIRouter, Depends, status, Query, UploadFile, File
from sqlalchemy.orm import Session 
from listing.dtos import CategoryOut, ListingOut, ListingCreate, ListingUpdate
from app.db import get_db
from app.helpers import is_authenticated, get_optional_user
from app.models import Condition
from listing.dtos import ReportCreate
from listing import controller

category_routes = APIRouter(prefix="/categories", tags=["category"])

@category_routes.get("/", response_model=list[CategoryOut], status_code=status.HTTP_200_OK)
def read_categories(db: Session = Depends(get_db)):
    return controller.get_categories(db)



listing_routes = APIRouter(prefix="/listings", tags=["listing"])



@listing_routes.post("/", status_code=status.HTTP_201_CREATED, response_model=ListingOut)
def add_listing(
    body: ListingCreate,
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.create_listing(current_user, db, body)

@listing_routes.get("/", response_model=list[ListingOut], status_code=status.HTTP_200_OK)
def browse_listings(
    q: str | None = None,
    category_id: int | None = None,
    min_price: int | None = Query(default=None, ge=0),
    max_price: int | None = Query(default=None, ge=0),
    condition: Condition | None = None,
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=20, ge=1, le=50),
    current_user = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    listings = [
        ListingOut.model_validate(l)
        for l in controller.get_listings(
            db, q, category_id, min_price, max_price, condition, skip, limit
        )
    ]
    if current_user is None:
        for l in listings:
            l.seller.phone = None
    return listings

@listing_routes.get("/me", response_model=list[ListingOut])
def read_my_listings(
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.get_my_listings(current_user, db)


@listing_routes.get("/{listing_id}", response_model=ListingOut)
def read_listing(
    listing_id: int,
    current_user = Depends(get_optional_user),
    db: Session = Depends(get_db),
):
    listing = ListingOut.model_validate(controller.get_listing(listing_id, db))
    if current_user is None:
        listing.seller.phone = None
    return listing

@listing_routes.patch("/{listing_id}/sold", response_model=ListingOut)
def sell_listing(
    listing_id: int,
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.mark_sold(listing_id, current_user, db)



@listing_routes.delete("/{listing_id}", status_code=status.HTTP_204_NO_CONTENT)
def remove_listing(
    listing_id: int,
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    controller.delete_listing(listing_id, current_user, db)


@listing_routes.patch("/{listing_id}", response_model=ListingOut)
def edit_listing(
    listing_id: int,
    body: ListingUpdate,
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.update_listing(listing_id, body, current_user, db)



@listing_routes.post(
    "/{listing_id}/images",
    response_model=ListingOut,
    status_code=status.HTTP_201_CREATED,
)
def upload_image(
    listing_id: int,
    file: UploadFile = File(...),
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.add_listing_image(listing_id, file, current_user, db)

@listing_routes.post("/{listing_id}/report", status_code=status.HTTP_201_CREATED)
def report(
    listing_id: int,
    body: ReportCreate,
    current_user = Depends(is_authenticated),
    db: Session = Depends(get_db),
):
    return controller.report_listing(listing_id, body, current_user, db)