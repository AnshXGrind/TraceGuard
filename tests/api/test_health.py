"""Tests for the initial TraceGuard API."""

import pytest
from fastapi.testclient import TestClient

from traceguard.api.main import create_app
from traceguard.core.config import Settings


@pytest.fixture
def client() -> TestClient:
    """Create an isolated API test client."""
    settings = Settings(
        environment="test",
        log_level="ERROR",
    )

    return TestClient(create_app(settings))


def test_root_returns_application_metadata(client: TestClient) -> None:
    response = client.get("/")

    assert response.status_code == 200

    payload = response.json()

    assert payload["name"] == "TraceGuard"
    assert payload["version"] == "0.1.0"
    assert payload["environment"] == "test"


def test_liveness_endpoint(client: TestClient) -> None:
    response = client.get("/api/v1/health/live")

    assert response.status_code == 200
    assert response.json() == {"status": "alive"}


def test_readiness_endpoint(client: TestClient) -> None:
    response = client.get("/api/v1/health/ready")

    assert response.status_code == 200

    payload = response.json()

    assert payload["status"] == "ready"
    assert payload["checks"]["application"] == "ok"


def test_openapi_schema_is_available(client: TestClient) -> None:
    response = client.get("/openapi.json")

    assert response.status_code == 200

    schema = response.json()

    assert schema["info"]["title"] == "TraceGuard"
    assert "/api/v1/health/live" in schema["paths"]
