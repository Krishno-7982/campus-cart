from fastapi import FastAPI
from app import models
from app.db import engine, Base

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Campus Cart")


@app.get("/")
def read_root():
    return {"message": "Welcome to Campus Cart"}