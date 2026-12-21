# ADR-001: Begin with a Modular Monolith

**Status:** Accepted  
**Date:** 2026-12-21

## Context

TraceGuard has multiple intelligence capabilities, but its initial workload
is small and will run on a personal development machine.

Starting with distributed microservices would introduce deployment,
networking, orchestration and operational complexity before those
capabilities are needed.

## Decision

Begin with a modular monolith.

Keep ingestion, quality, detection, model monitoring, dependency graph,
root-cause analysis and incident management logically separated.

## Consequences

Positive:
- Simpler local development.
- Easier debugging.
- Lower infrastructure overhead.
- Easier integration testing.
- Clear module ownership and interfaces.

Trade-offs:
- Components initially share a deployment lifecycle.
- Independent scaling is limited.
- Module boundaries must be maintained carefully.

## Revisit when

A measurable workload or reliability requirement justifies extracting
one or more modules into separate services.
