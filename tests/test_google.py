import pytest
from fastapi.testclient import TestClient

from auth.main import main_app

PING_URL = "/api/v1/auth/ping"
URI_URL = "/api/v1/auth/google"


@pytest.fixture
def client():
    return TestClient(main_app)


class TestGoogleOAuth:
    def test_ping(self, client: TestClient):
        r = client.get(PING_URL)
        assert r.status_code == 200

    def test_get_uri(self, client: TestClient):
        r = client.get(URI_URL, follow_redirects=False)
        assert r.status_code == 307
