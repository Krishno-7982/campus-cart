from fastapi import APIRouter, Depends, status, BackgroundTasks, Request
from sqlalchemy.orm import Session
from app.config import settings
from app.mail import send_email
from app.db import get_db
from app.helpers import is_authenticated
from user import controller
from user.dtos import UserSchema, UserResponseSchema, LoginSchema
from app.limiter import limiter


user_routes = APIRouter(prefix="/user", tags=["user"])




@user_routes.post("/register", response_model=UserResponseSchema,
                  status_code=status.HTTP_201_CREATED)
@limiter.limit("3/minute")
def create_user(
    request: Request,
    body: UserSchema,
    bg_tasks: BackgroundTasks,
    db: Session = Depends(get_db),
):
    user = controller.register(body, db)
    token = controller.create_verification_token(user.id)
    link = f"{settings.BASE_URL.rstrip('/')}/user/verify?token={token}"
    bg_tasks.add_task(send_email, [user.email], user.name, link)
    return user


@user_routes.post("/login")
@limiter.limit("5/minute")
def login(request: Request, body: LoginSchema, db: Session = Depends(get_db)):
    return controller.login_user(body, db)

@user_routes.get("/me", response_model=UserResponseSchema)
def read_me(current_user = Depends(is_authenticated)):
    return current_user


@user_routes.get("/verify")
def verify(token: str, db: Session = Depends(get_db)):
    return controller.verify_email(token, db)