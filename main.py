from fastapi import FastAPI
from app import models
from app.db import engine, Base
from user.routers import user_routes
from app.seed import seed_categories
from listing.routers import category_routes, listing_routes


Base.metadata.create_all(bind=engine)
seed_categories()


app = FastAPI(title="Campus Cart")

app.include_router(user_routes)
app.include_router(category_routes)
app.include_router(listing_routes)




@app.get("/")
def read_root():
    return {"message": "Welcome to NIT Meghalaya's CampusCart"}

