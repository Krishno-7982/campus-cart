import os
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from slowapi import _rate_limit_exceeded_handler
from slowapi.errors import RateLimitExceeded

from app import models
from app.limiter import limiter
from app.seed import seed_categories
from user.routers import user_routes
from listing.routers import category_routes, listing_routes

os.makedirs("uploads", exist_ok=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    seed_categories()   # runs once when the server starts
    yield


app = FastAPI(title="Campus Cart", lifespan=lifespan)

app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
    ],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/uploads", StaticFiles(directory="uploads"), name="uploads")

app.include_router(user_routes)
app.include_router(category_routes)
app.include_router(listing_routes)


@app.get("/")
def read_root():
    return {"message": "Welcome to NIT Meghalaya's CampusCart"}