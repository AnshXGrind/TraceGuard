# TraceGuard

**Autonomous AI Reliability, ML Observability and Data Intelligence Platform**

TraceGuard is an engineering and research project focused on detecting,
investigating and diagnosing reliability problems in data pipelines,
machine learning models and AI-powered production systems.

## Project status

**Current stage:** Repository foundation and automated quality gate.

The initial repository is intentionally minimal. Product functionality
will be implemented incrementally and supported by reproducible tests.

## Core objectives

1. Data quality intelligence.
2. Statistical and machine-learning anomaly detection.
3. ML model observability and drift monitoring.
4. Dependency-aware root-cause diagnosis.
5. Incident management and reliability intelligence.
6. Controlled fault injection and benchmark evaluation.

## Engineering principles

- Evidence-based detection and diagnosis.
- Statistical baselines before complex deep learning.
- Reproducible experiments.
- Clear separation of research and production code.
- Modular architecture before distributed architecture.
- Human approval before automated remediation.
- No hardcoded credentials or secrets.

## Initial technology direction

| Area | Technology |
|---|---|
| Language | Python 3.12 |
| Backend | FastAPI |
| Data processing | Polars |
| Validation | Pydantic |
| ML | Scikit-learn |
| Deep learning | PyTorch |
| Database | PostgreSQL |
| Experiment tracking | MLflow |
| Metrics | Prometheus |
| Tracing | OpenTelemetry |
| Frontend | React + TypeScript |
| Containers | Docker |

Technologies will be evaluated before implementation.

## Repository structure

```text
docs/           Product, architecture and research documentation
src/            Python application packages
tests/          Automated tests
scripts/        Development and verification scripts
configs/        Non-secret application configuration
data/           Local datasets; raw data is excluded from Git
```

## Development environment

The supported Python version is 3.12.

Verify the interpreter:

```powershell
py -3.12 --version
```

Run the complete local quality gate:

```powershell
.\scripts\verify.ps1
```

This script creates a local virtual environment when needed, installs
the development dependencies, runs Ruff, executes pytest and checks
Python compilation.

## Continuous integration

GitHub Actions automatically runs the quality checks on pushes to
`main` and pull requests targeting `main`.

## Research and evaluation

Detector evaluation will include precision, recall, F1, PR-AUC,
false-positive rate, detection delay and computational overhead.

Root-cause evaluation will include Top-1 accuracy, Top-3 accuracy
and mean reciprocal rank.

All experiments should record dataset versions, configuration,
random seeds and evaluation methodology.

## Security

- Never commit `.env` files.
- Never commit access tokens or passwords.
- Keep datasets and generated model artifacts outside Git.
- Store only non-secret configuration in the repository.

## Current development stage

See `docs/PRD.md` and `docs/project-status.md`.

## License

A project license will be selected and added before the first public release.

## Running the backend API

Install dependencies and run all quality checks:

```powershell
.\scripts\verify.ps1
```

Start the local API:

```powershell
.\scripts\run-api.ps1
```

Interactive OpenAPI documentation:

http://127.0.0.1:8000/docs

Initial health endpoints:

- `/api/v1/health/live`
- `/api/v1/health/ready`

The readiness endpoint currently reports application-process readiness.
External dependency checks will be added in later milestones.
