from fastapi import FastAPI
from app import models
from app.db import engine, Base
from user.routers import user_routes
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Campus Cart")

app.include_router(user_routes)


@app.get("/")
def read_root():
    return {"message": "Welcome to NIT Meghalaya's CampusCart"}

