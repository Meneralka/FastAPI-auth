import pytest

from fastapi.testclient import TestClient

from auth.main import main_app

PING_URL = "/api/v1/auth/ping"
GOOGLE_URI_URL = "/api/v1/auth/google"


@pytest.fixture
def client():
    return TestClient(main_app, follow_redirects=False)


class TestAuth:

    def test_ping(self, client):
        r = client.get(PING_URL)
        assert r.status_code == 200

    def test_get_uri(self, client):
        r = client.get(GOOGLE_URI_URL)
        assert r.status_code == 307
