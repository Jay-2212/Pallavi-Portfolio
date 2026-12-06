"""Smoke tests for the portfolio routes."""
import pytest

from app import app as flask_app


@pytest.fixture()
def client():
    flask_app.config.update(TESTING=True)
    return flask_app.test_client()


@pytest.mark.parametrize("path", ["/", "/experience", "/education", "/contact"])
def test_pages_render(client, path):
    assert client.get(path).status_code == 200


def test_unknown_path_returns_404(client):
    assert client.get("/no-such-page").status_code == 404
