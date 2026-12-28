import pytest
from fastapi.testclient import TestClient

from app.main import app

# TODO: override get_db to use a separate TEST database (never your real one)
#       so tests can create and wipe data safely.


@pytest.fixture
def client():
    return TestClient(app)

# TODO: fixtures that create a normal user and an admin, and return auth headers
