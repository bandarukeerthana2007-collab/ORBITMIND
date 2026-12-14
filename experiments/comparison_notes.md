
# ORBITMIND - Scheduler Comparison

## Experiment 1: Initial Synthetic Dataset

| Metric | Original Scheduler | Constraint-Aware Scheduler |
|---|---:|---:|
| Total missions | 5 | 5 |
| Scheduled missions | 5 | 5 |
| Unscheduled missions | 0 | 0 |
| Completion rate | 100% | 100% |

## Constraint-Aware Scheduler Resource Results

| Satellite | Battery Remaining | Storage Remaining | Missions |
|---|---:|---:|---:|
| SAT-01 | 40 | 48 | 2 |
| SAT-02 | 30 | 37 | 2 |
| SAT-03 | 20 | 60 | 1 |

## Original Scheduler Failure Experiment

| Metric | Result |
|---|---:|
| Original completion rate | 100% |
| Recovery completion rate | 80% |
| Missions lost | 1 |

## Initial Observation

Both schedulers completed all five missions in the initial synthetic dataset.

The constraint-aware scheduler additionally tracks storage consumption.

Further experiments are required to evaluate performance under tighter resource constraints and satellite failures.
