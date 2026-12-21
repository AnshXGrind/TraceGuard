# TraceGuard - Initial Event Envelope

**Version:** Draft 0.1  
**Status:** Proposed contract; subject to review.

## 1. Purpose

A common event envelope allows ingestion, detection, correlation and
incident modules to exchange normalized observations.

The event envelope is not intended to replace raw metrics, logs or traces.

## 2. Proposed fields

| Field | Type | Purpose |
|---|---|---|
| event_id | UUID | Unique event identifier |
| schema_version | String | Event contract version |
| event_type | String | Type of observation |
| occurred_at | UTC timestamp | When the event occurred |
| observed_at | UTC timestamp | When TraceGuard observed it |
| source | String | Producing system |
| component_id | String | Related system component |
| severity | String | Informational, warning, error or critical |
| attributes | Object | Structured event-specific evidence |
| correlation_id | Optional string | Related workflow or incident |
| trace_id | Optional string | Associated distributed trace |

## 3. Design constraints

- Timestamps should be timezone-aware and normalized to UTC.
- Event identifiers must be unique.
- Event types should use controlled naming conventions.
- Attributes must be structured rather than unbounded free-form text.
- Event schemas must be versioned.
- The ingestion layer must validate event contracts.
- Duplicate delivery must be considered.

## 4. Important distinction

An event is an observation or occurrence.

A metric is a measured value over time.

A trace represents execution across one or more operations.

A log records an application or system message.

These should not be conflated into one database structure.

## 5. Pending decisions

- Event serialization format.
- Retention policy.
- Idempotency strategy.
- Correlation identifier propagation.
- Metric storage model.
- Event partitioning strategy.

These decisions will be made when the ingestion and storage modules are designed.
