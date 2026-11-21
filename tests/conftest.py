import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.config import settings
from app.db import Base, get_db
from app.models import Category
from main import app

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

    monkeypatch.setattr("user.routers.send_email", fake_send_email)
    monkeypatch.setattr(settings, "ALLOWED_EMAIL_DOMAIN", "")
    yield TestClient(app)
    app.dependency_overrides.clear()