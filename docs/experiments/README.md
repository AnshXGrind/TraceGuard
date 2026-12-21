# TraceGuard - Experimentation Protocol

## Purpose

Experiments must be repeatable and comparable.

## Required experiment metadata

- Experiment ID.
- Dataset name and version.
- Dataset split.
- Model and detector version.
- Configuration.
- Random seed.
- Execution environment.
- Start and finish timestamps.
- Evaluation metrics.
- Output artifact locations.

## Evaluation principles

1. Use time-ordered splits for temporal data.
2. Prevent training/test leakage.
3. Tune thresholds only on training or validation data.
4. Report precision, recall, F1 and PR-AUC.
5. Measure false-positive rates.
6. Measure detection delay.
7. Report computational overhead.
8. Evaluate unseen fault scenarios separately.
9. Record failed runs rather than silently discarding them.
10. Compare against simple baselines.

## Root-cause evaluation

Report:
- Top-1 root-cause accuracy.
- Top-3 root-cause accuracy.
- Mean reciprocal rank.
- Evidence availability.
- Performance on multiple simultaneous faults.

Correlation must not be presented as proof of causation.
