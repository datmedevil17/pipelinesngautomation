# CDS-133701 fixtures

Fixtures for stage execution data propagation (`stage.executionData` / STAGE_DATA).

- `manifests/bluegreen/` : K8s BG manifests (deployment + service, `${harnessColor}`), meant to be
  used as the service manifest through a classic GitHub connector pointing at this repo
  (path: `CDS-133701-test/manifests/bluegreen`).
- `pipelines/` : Unified (v1) pipelines used to observe today's behaviour before the change.
  - `01-custom-stage-writer-reader.yaml` : stage with no service/env/infra; step 1 writes an output,
    step 2 reads it via `stage.steps.<id>.output.outputVariables`.
