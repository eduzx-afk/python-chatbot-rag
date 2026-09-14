import pytest
from fastapi.testclient import TestClient

from pybot.api.routes import app


@pytest.fixture
def client():
    return TestClient(app)
