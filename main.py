from fastapi import FastAPI
from app import models
from app.db import engine, Base
from user.routers import user_routes
from app.seed import seed_categories
from listing.routers import category_routes, listing_routes
import os
from fastapi.staticfiles import StaticFiles
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded
from app.limiter import limiter

Base.metadata.create_all(bind=engine)
seed_categories()


app = FastAPI(title="Campus Cart")

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)


app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(user_routes)
app.include_router(category_routes)
app.include_router(listing_routes)




@app.get("/")
def read_root():
    return {"message": "Welcome to NIT Meghalaya's CampusCart"}

