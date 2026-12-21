# ADR-002: Initial Storage Strategy

**Status:** Accepted  
**Date:** 2026-12-21

## Context

TraceGuard needs durable incident and application records, as well as
datasets and experimental artifacts.

The initial system should remain free to run locally and avoid operating
multiple storage systems without a clear need.

## Decision

Use PostgreSQL as the initial relational system of record.

Use local files and Parquet for experimental datasets and intermediate
analytical data.

Do not introduce a separate time-series database or graph database in
the initial MVP.

## Consequences

Positive:
- Familiar relational data model.
- Strong transactional support.
- Simple local development.
- Lower infrastructure complexity.

Trade-offs:
- Large-scale time-series workloads may eventually need specialized storage.
- Graph traversal may eventually need optimization.
- Local experiment artifacts require a retention policy.

## Revisit when

Benchmark results demonstrate a specific limitation in query performance,
storage cost, retention or graph traversal.
