# ADR-003: FastAPI Application Foundation

**Status:** Accepted

## Context

TraceGuard requires a typed HTTP API for exposing monitoring,
diagnostic and incident-management functionality.

## Decision

Use FastAPI with an application factory.

Centralize configuration with Pydantic Settings.

Separate API routes from core configuration and infrastructure code.

Use Uvicorn for local ASGI serving.

## Initial endpoints

- GET / : Application metadata.
- GET /api/v1/health/live : Process liveness.
- GET /api/v1/health/ready : Initial application readiness.
- GET /docs : OpenAPI interactive documentation.

## Readiness limitation

The initial readiness endpoint checks only application readiness.

Database, telemetry and other external dependency checks will be
introduced as those integrations are implemented.

## Testing

Use FastAPI TestClient and pytest for API behaviour tests.

## Consequences

- Explicit application creation.
- Testable configuration.
- Automatic OpenAPI documentation.
- Clear API module boundaries.
