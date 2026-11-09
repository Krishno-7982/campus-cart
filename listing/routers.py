from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session 
from listing.dtos import CategoryOut
from app.db import get_db
from app.helpers import is_authenticated

from listing import controller

category_routes = APIRouter(prefix="/categories", tags=["category"])

@category_routes.get("/", response_model=list[CategoryOut], status_code=status.HTTP_200_OK)
def read_categories(current_user = Depends(is_authenticated), db: Session = Depends(get_db)):
    return controller.get_categories(current_user, db)