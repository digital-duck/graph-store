# book-graph/pipeline-manifests Specification

## Purpose

How the asynchronous pipeline records its steps. Each step's `STEP.out.yaml` manifest is the proof it completed, so the dispatcher must never overwrite a step's own manifest, and read-only status queries must never change one; only dispatch repairs a manifest whose process has died.

## Requirements

### Requirement: A step's own manifest is not overwritten by its dispatcher
`spawn` SHALL write the RUNNING placeholder manifest before it starts the child process, and then record the child's pid, so the
child's own manifest writes are never replaced by the placeholder.

#### Scenario: Fast child
- **WHEN** a spawned step writes its manifest immediately after it starts
- **THEN** the manifest on disk is the child's, not `run: starting`

### Requirement: Status queries do not change manifests
`readiness`, `ready_tasks` and `status_rows` SHALL NOT write any file. A RUNNING manifest whose process is gone SHALL be
reported as "NOT_OK (process gone)" by those queries, and converted to NOT_OK on disk only by `dispatch`/`bgr next`.

#### Scenario: bgr status with a dead process
- **WHEN** a manifest is RUNNING and its pid is gone, and `bgr status` runs
- **THEN** it reports the step as process gone and the manifest file is byte-identical afterwards

#### Scenario: bgr next with a dead process
- **WHEN** the same manifest meets `bgr next`
- **THEN** the manifest becomes NOT_OK with the error "the process ended without finishing its manifest"
