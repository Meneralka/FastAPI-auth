import pytest

from fastapi.testclient import TestClient

from auth.main import main_app

PING_URL = "/api/v1/auth/ping"

@pytest.fixture
def client():
    return TestClient(main_app)


class TestAuth:

    def test_ping(self, client):
        r = client.get(PING_URL)
        assert r.status_code == 200
