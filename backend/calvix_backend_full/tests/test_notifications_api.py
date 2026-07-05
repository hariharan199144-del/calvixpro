from fastapi.testclient import TestClient

from app.api.auth import get_current_user
from app.database.database import get_db
from app.main import app
from app.models.user import User


class DummySession:
    def query(self, *args, **kwargs):
        return self

    def filter(self, *args, **kwargs):
        return self

    def order_by(self, *args, **kwargs):
        return self

    def limit(self, *args, **kwargs):
        return []


def override_current_user():
    return User(id=1, email='demo@example.com', full_name='Demo User', is_active=True, is_superuser=False)


def override_get_db():
    yield DummySession()


app.dependency_overrides[get_current_user] = override_current_user
app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)


def test_notifications_endpoint_returns_ok():
    response = client.get('/notifications/')
    assert response.status_code == 200
