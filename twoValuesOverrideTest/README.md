# twoValuesOverrideTest

    twoValuesOverrideTest/
      k8s/templates/deployment.yaml   <- manifest (ConfigMap proof + Deployment), NO values.yaml here
      values/values-1.yaml            <- manifest values[0]
      values/values-2.yaml            <- manifest values[1]
      overrides/override-1.yaml       <- "override" values manifest values[0]
      overrides/override-2.yaml       <- "override" values manifest values[1]
      service.yaml                    <- unified service (svc_two_values_override)
      pipeline.yaml                   <- simple unified pipeline

## Keys

| key            | values-1 | values-2 | override-1 | override-2 |
|----------------|----------|----------|------------|------------|
| fromValues1    | V1-APPLIED | -      | -          | -          |
| fromValues2    | -        | V2-APPLIED | -        | -          |
| fromOverride1  | -        | -        | OV1-APPLIED | -         |
| fromOverride2  | -        | -        | -          | OV2-APPLIED |
| valuesPair     | values-1 | values-2 | -          | -          |
| overridePair   | -        | -        | override-1 | override-2 |
| winner         | values-1 | values-2 | override-1 | override-2 |
| replicaCount   | 1        | 2        | 3          | 4          |

`<no value>` in any `from*` key = that file was never applied.
Pair / winner keys show the precedence order (last applied wins).
