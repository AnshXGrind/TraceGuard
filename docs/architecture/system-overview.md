# TraceGuard - System Architecture

**Version:** 0.1  
**Status:** Proposed architecture

## 1. Architectural style

Start with a modular monolith.

The major intelligence modules have explicit interfaces but initially
run within one application and deployment environment.

Components should be extracted into separate services only when justified
by workload, scaling, reliability or independent deployment requirements.

## 2. Logical components

### Data ingestion

Accepts batch records and simulated event streams.

Responsibilities:
- Input validation.
- Event normalization.
- Timestamp handling.
- Source identification.

### Data quality engine

Responsibilities:
- Schema checks.
- Completeness checks.
- Freshness checks.
- Statistical validation.
- Feature distribution monitoring.

### Detection engine

Responsibilities:
- Statistical anomaly detection.
- Baseline machine-learning detectors.
- Temporal model experiments.
- Detector evaluation.

### Model monitoring engine

Responsibilities:
- Prediction monitoring.
- Labelled performance evaluation.
- Drift monitoring.
- Model version tracking.

### Dependency graph

Represents relationships between data sources, pipelines,
features, models and inference services.

### Root-cause engine

Correlates events and ranks candidate causes using dependency,
temporal and supporting evidence.

### Incident engine

Manages:
- Incident creation.
- Deduplication.
- Severity.
- Status transitions.
- Impact assessment.
- Recovery verification.

### API and dashboard

The API exposes platform functionality. The dashboard provides
health summaries, incident history and evidence-based investigation.

## 3. Initial data flow

Source data and telemetry
    -> Ingestion and normalization
    -> Quality and monitoring checks
    -> Detection events
    -> Temporal and dependency correlation
    -> Incident creation
    -> Root-cause ranking
    -> Dashboard and recovery recommendations

## 4. Initial infrastructure

- Python application.
- FastAPI when the API milestone begins.
- PostgreSQL for durable application records.
- Local files and Parquet for experimental datasets.
- MLflow for model experiments.
- Prometheus and OpenTelemetry in a later infrastructure milestone.
- React and TypeScript for the dashboard.

## 5. Scaling strategy

Initially optimize for a single developer machine.

Do not add a message broker, graph database, distributed compute cluster
or Kubernetes without measurable justification.

## 6. Architecture principles

- Modules must be independently testable.
- Research code must not become hidden application logic.
- Data contracts must be versioned.
- Diagnostic outputs must preserve supporting evidence.
- Correlation must not be presented as proven causation.
- All fault experiments must be reproducible.
