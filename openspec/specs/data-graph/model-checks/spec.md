# data-graph/model-checks Specification

## Purpose

Defines what `dgr validate` and `dgr check` report about a semantic model's references, dependencies and sources, so that a model with a gap is not reported as sound.

## Requirements

### Requirement: Metric dependency cycles are errors
The checks SHALL report an error with code `METRIC_CYCLE` when metrics depend on one another in a cycle, directly or through other metrics, naming the metrics on the cycle. `dgr validate` and `dgr check` SHALL then exit 1.

#### Scenario: Two model-scoped metrics reference each other
- **GIVEN** a model with metrics `m1 = m2 + 1` and `m2 = m1 + 1`
- **WHEN** the model is checked
- **THEN** an error `METRIC_CYCLE` names `m1` and `m2`, and the command exits 1

#### Scenario: A cycle through a dataset-scoped metric
- **GIVEN** a dataset metric `a` that references the dataset's metric `b`, and `b` references `a`
- **WHEN** the model is checked
- **THEN** an error `METRIC_CYCLE` names both metrics

#### Scenario: Metrics that depend on others without a cycle
- **GIVEN** `m2 = m1 + 1` and `m1` names only fields
- **WHEN** the model is checked
- **THEN** no `METRIC_CYCLE` is reported

### Requirement: Datasets with the same last source name are flagged
The checks SHALL warn with code `AMBIGUOUS_SOURCE` when two datasets declare different `source` values whose last dotted part is the same, because `ask` and `profile` read a source by that part when the full name is not a table.

#### Scenario: Same table name in two schemas
- **GIVEN** datasets with sources `sales.orders` and `archive.orders`
- **WHEN** the model is checked
- **THEN** a warning `AMBIGUOUS_SOURCE` names both datasets, and the exit code is unchanged by it

#### Scenario: Two datasets over one source
- **GIVEN** two datasets whose `source` is exactly `orders`
- **WHEN** the model is checked
- **THEN** no `AMBIGUOUS_SOURCE` is reported
