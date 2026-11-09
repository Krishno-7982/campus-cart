from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.db import get_db
from app.helpers import is_authenticated
from user import controller
from user.dtos import UserSchema, UserResponseSchema, LoginSchema

user_routes = APIRouter(prefix="/user", tags=["user"])


@user_routes.post("/register", response_model=UserResponseSchema,
                  status_code=status.HTTP_201_CREATED)
def create_user(body: UserSchema, db: Session = Depends(get_db)):
    return controller.register(body, db)


@user_routes.post("/login")
def login(body: LoginSchema, db: Session = Depends(get_db)):
    return controller.login_user(body, db)

@user_routes.get("/me", response_model=UserResponseSchema)
def read_me(current_user = Depends(is_authenticated)):
    return current_user