# Development backlog

## Completed — 2026-11-12

- Added a deterministic, nine-condition synthetic gait event benchmark, independent reference events, one-to-one evaluation and reproducible reports.
- Added detector/summary input validation, exact minimum-sample spacing and regression tests.
- Added pinned dependencies and read-only GitHub Actions validation with daily report artifacts.

## Completed — 2026-11-13

Independent fixed-height event-detector baseline.

## Completed — 2026-11-14

Bounded event-time jitter with independent timing/noise channels.

## Completed — 2026-11-15

Expose interval sample size and separate sample-SD variability.

## Completed — 2026-11-17

Flattened-signal gap scenarios.

## Completed — 2026-11-18

Paired additive motion-burst scenarios.

## Completed — 2026-11-19

Independent noise-realization sensitivity.

## Completed — 2026-11-20

Paired motion effects over noise realizations.

## Next priorities

1. Compare flattened-gap effects over paired noise realizations with explicit reference populations.
2. Add independently checked summary uncertainty without subject-population claims.
3. Review public gait dataset terms and subject-wise evaluation.

## Completed — 2026-11-21

Evaluate paired flattened gaps across noise realizations.

## Completed — 2026-11-24

Paired gap-effect summaries.

## Current ordered next steps

1. Compare a distinct detector baseline under the same paired gap conditions; keep real missing-value handling separate.
2. Review public-data terms, exact release/checksums and subject mappings before ingestion; keep synthetic and public-data evaluation distinct.

## Completed — 2026-11-25

Independent baseline on paired flattened gaps.

## Current next steps

1. Compare paired baseline error differences without treating noise seeds as independent human participants.
2. Review real-data license/version/checksums and subject mappings before ingestion.

## Completed — 2026-11-26

Validate paired gap-summary inputs.

## Current ordered next steps

1. Compare paired baseline error differences over the existing noise-only scenario grid.
2. Review official data terms/version/checksums and subject mapping before any real-data ingestion.


## Completed — 2026-11-28

Paired detector comparison. Prominence-minus-fixed-height F1 on identical flattened-gap noise realizations, separately against nominal/present reference events; signed descriptive ranges, direction counts and defined-pair counts. Noise seeds are not human participants; no population interval or detector selection.

## Next ordered work

1. Review these conditional diagnostics before expanding experiments; keep descriptive scenarios separate from statistical uncertainty.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.


## Completed — 2026-11-29

Paired conditional timing errors. Report paired prominence-minus-fixed-height timing MAE separately for nominal/present gap references. Matched-event sets may differ between detectors, so interpret with F1/miss/extra counts; undefined errors are not zeros.

## Next ordered work

1. Review conditional strata and failure patterns before changing methods; avoid selecting favorable scenarios.
2. Review exact public-data release/terms/checksums/participant mapping before integration.


## Completed — 2026-11-30

Preserve matching cost and timing range. Exact rational accumulation of measured absolute errors preserves the secondary matching objective without floating sum overflow; statistics.mean keeps a representable timing MAE finite. Reject boolean timestamps/tolerance. This remains ordered one-to-one synthetic event evaluation, not participant validation.

## Current ordered next work

1. Review numerical-domain and residual/model-mismatch limits before expanding scenarios.
2. Review exact public release/terms/checksums and participant mapping before real-data ingestion.


## Completed — 2026-12-01

Shared-event timing comparison. Match both detectors independently, then intersect reference-event indices before comparing their timing errors on flattened-gap scenarios. Preserve per-detector matched counts and undefined disjoint cases; descriptive mean across predeclared noise realizations, not participant uncertainty. Existing own-match metrics and F1 remain visible.

## Next ordered work

1. Review these fixed comparisons and model assumptions before expanding methods.
2. Review exact public release/terms/checksums and participant mapping before real-data integration.

## 2026-12-02

Added signed detected-minus-reference timing bias on the existing optimal matches; positive means late, null when no matches. No event reassignment or synthetic generator changes.

Next: retain predeclared comparisons; verify public release provenance before data integration.

## 2026-12-03

Partition matched events into early, exactly aligned and late counts so cancelling signed timing biases remain interpretable. Existing optimal matches/tolerance unchanged. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

## 2026-12-04

Validate direct generator inputs and representable sample counts before using RNG or allocating samples. Unsupported cadence, negative/bool noise and ambiguous jitter fail explicitly; primary valid generators unchanged.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.
