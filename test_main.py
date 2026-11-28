from main import app
from fastapi.testclient import TestClient

client = TestClient(app)


def test_root():
    response = client.get("/")
    assert response.status_code == 200


def test_countries():
    response = client.get("/countries")
    assert response.status_code == 200
    assert sorted(response.json()) == ["England", "France", "Germany", "Italy", "Peru", "Portugal", "Spain"]


def test_region_cities() -> None:
    """Return the exact city list for a known region."""
    response = client.get("/regions/Spain")
    assert response.status_code == 200
    assert response.json() == ["Seville"]


def test_unknown_region_returns_404() -> None:
    """Return the agreed error detail when a region is unknown."""
    response = client.get("/regions/Unknown")
    assert response.status_code == 404
    assert response.json() == {"detail": "Region not found"}


def test_post_to_region_cities_returns_405() -> None:
    """Reject POST requests to the GET-only city-list route."""
    response = client.post("/regions/Spain")
    assert response.status_code == 405


def test_region_route_is_in_openapi() -> None:
    """Expose the region city-list route in the OpenAPI schema."""
    response = client.get("/openapi.json")
    assert response.status_code == 200
    assert "/regions/{region}" in response.json()["paths"]


def test_region_monthly_weather() -> None:
    """Preserve the expected regional monthly weather response."""
    response = client.get("/regions/Spain/Seville/January")
    assert response.status_code == 200
    assert response.json() == {"high": 61, "low": 41}