import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.limiter import limiter
from app.config import settings
from app.db import Base, get_db
from app.models import Category
from main import app
from app.models import User

assert "test" in settings.TEST_DATABASE_URL, "TEST_DATABASE_URL must point to  a test database"

test_engine = create_engine(settings.TEST_DATABASE_URL)
TestSession = sessionmaker(autoflush=False, bind=test_engine)

@pytest.fixture(autouse=True)
def fresh_db():
    Base.metadata.drop_all(bind=test_engine)
    Base.metadata.create_all(bind=test_engine)
    db = TestSession()
    db.add(Category(name="Books"))
    db.commit()
    db.close()
    yield

@pytest.fixture
def client(monkeypatch):
    def override_get_db():
        db = TestSession()
        try:
            yield db
        finally:
            db.close()

    app.dependency_overrides[get_db] = override_get_db

    async def fake_send_email(*args, **kwargs):
        pass

    monkeypatch.setattr(limiter, "enabled", False)
    monkeypatch.setattr("user.routers.send_email", fake_send_email)
    monkeypatch.setattr(settings, "ALLOWED_EMAIL_DOMAIN", "")
    yield TestClient(app)
    app.dependency_overrides.clear()



@pytest.fixture
def make_user_token(client):
    def _make(email="seller@example.com"):
        client.post("/user/register", json={
            "name": "Seller", "email": email, "password": "password123",
            "phone": "9876543210",
        })
        db = TestSession()
        db.query(User).filter(User.email == email).update({"is_verified": True})
        db.commit()
        db.close()
        r = client.post("/user/login", json={"email": email, "password": "password123"})
        return r.json()["access_token"]
    return _make

