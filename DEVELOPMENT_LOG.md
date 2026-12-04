# Development log

## 2026-11-12 — reproducible gait event benchmark

Added nine fixed synthetic cadence/noise conditions with known event centers, independent of detector output. Ordered one-to-one matching maximizes true positives before minimizing timing error; no detection can count twice. Reports include false positives, false negatives, F1, timing MAE and cadence error. Detector inputs and summary indices now reject invalid/nonfinite values. Minimum detection spacing uses the ceiling in samples so it cannot round below the requested physical interval.

Local validation: Python 3.11.0; 17 tests, deterministic export, independent recomputation, artifact tamper rejection, diff whitespace check and actionlint 1.7.12. Pinned numpy 2.2.6, pandas 2.3.2 and scipy 1.16.2 match the installed runtime. Shellcheck is not available locally. Hosted validation is linked from the repository Actions page and is checked after publication.

No participant data, clinical fall-risk model or completed multimodal device validation is implied. The existing academic IMU/FSR/PPG concept remains distinct from this new synthetic acceleration-only benchmark.

## 2026-11-13

Independent fixed-height step baseline with event-error comparison.

Adds a predeclared 0.125 g threshold above record median, local maxima and chronological refractory selection. It does not call the main SciPy prominence detector, and its thresholds are not selected on this evaluation grid. Both detectors use the same minimum interval and analytic references; results include baseline event FP/FN/F1 for every existing condition. A baseline is not clinical validation.

Validation: full unittest suite, pipeline regeneration and byte-for-byte verifier, diff review; GitHub validation outcome is tracked after push. No workflow/permission changes.

## 2026-11-14

Bounded event-time jitter with independent timing/noise channels.

Adds nine stress cases with independently seeded uniform timing offsets, half-width min(0.06 s, 0.2 periods), plus full jitter_data.csv and fingerprints. Actual perturbed centers define event truth; nominal cadence remains a generator setting. Both detectors are evaluated without tuning; the original nine regular-timing cases are retained.

Validation before publication: full unittest suite, regenerated pipeline artifacts, byte-for-byte verification and diff review. Workflow configuration/permissions unchanged; existing policy tests pass. Hosted CI is followed after the tested source is published.

## 2026-11-15

Expose interval sample size and separate sample-SD variability.

Adds interval_count and sample_interval_cv_percent (sample SD, ddof=1), undefined with fewer than two intervals. Existing interval_cv_percent retains population SD, ddof=0, so historical semantics are preserved. The sample-CV ratio is not claimed to be an unbiased estimator or a clinical fall-risk score.

Validation before publication: full unittest suite, pipeline regeneration/byte verifier, diff review and existing workflow-policy tests. Workflows and permissions unchanged. Hosted validation is followed after publication.

## 2026-11-17 — Flattened-signal gap scenarios

Completed the retained, unpublished implementation from November 16. Added nine deterministic finite flattening scenarios: replace [0.4T,0.5T) by 1 g while retaining timestamps. Evaluate separately against nominal events and reference centers outside the gap. This is not support for real NaN/missing samples, participant gait, or clinical fall-risk prediction. Full-precision masked signal hashes reproduce from the generator/config, not the rounded base CSV. Tests cover mask boundaries, invalid intervals, reference accounting and exact regeneration. Full unit tests, pipeline regeneration and artifact verification run before publication; no workflow or permission changes.

## 2026-11-18 — Paired additive motion-burst scenarios

Nine motion conditions add a fixed 0.4 g, 2.7 Hz sinusoid under a sin-squared envelope on [0.3T,0.6T). Original pulse centers and paired noise are unchanged. Both predeclared detectors are scored against independent event truth. Tests check analytic envelope samples, exact untouched boundaries, invalid inputs, full-precision signal hashes and independently recomputed metrics. This is a teaching acceleration surrogate, not measured participant motion or clinical fall-risk validation. Full suite: 33 tests passed; pipeline generation, independent --verify and diff checks passed before publication. No workflow/permission changes; workflow policy tests passed.

## 2026-11-19 — Independent noise-realization sensitivity

Added ten predeclared noise seeds per cadence/noise cell with fixed regular event times and detector. Reports each replicate hash/metrics plus descriptive F1 min/mean/max and defined-value count. This measures within-cell noise-only sensitivity, not population uncertainty, confidence intervals or clinical fall risk. Realizations are paired across cells and must not be pooled as independent samples. Original benchmark seeds/results remain separate. Tests independently reconstruct each signal/metric, verify seed-invariant zero-noise output and validate seed specifications. Full suite: 36 tests passed; pipeline generation, independent --verify and diff checks passed before publication. No workflow or permission changes; workflow policy tests passed.

## 2026-11-20 — Paired motion effects over noise realizations

Each predeclared noise realization now applies the same fixed motion burst to its own base signal, preserving independent event truth. Reports motion signal hashes/F1 and original-minus-motion paired F1 min/mean/max, including negative differences when motion happens to improve scores. These are descriptive noise-only pairs, not confidence intervals or subject-population claims. Tests reconstruct hashes/scores and use identity perturbations to prove exactly zero paired effect. Full suite: 38 tests passed; pipeline generation, independent --verify and diff checks passed before publication. Workflow policy tests passed without workflow/permission changes.

## 2026-11-21 — Evaluate paired flattened gaps across noise realizations

Each existing noise replicate now exports independently reproducible gap-signal hash and both nominal-reference and present-reference metrics/counts. Original and motion conditions retained. Reconstruct gaps via independent sample assignment and recompute both event populations. Descriptive synthetic scenario results, not missing-value handling or population uncertainty.

Validation: full existing suite plus new tests (39 passed), pipeline generation and independent --verify, scoped diff review and git diff --check before publication. Hosted CI is followed after pushing. Existing read-only validation/publisher workflows unchanged; workflow-policy tests included.

## 2026-11-24 — Paired gap-effect summaries

Summarize original-minus-flattened-gap F1 within each noise cell for nominal and present reference populations separately. Export defined pair count, mean and extrema; retain negative effects and null when no pairs are defined. Hand fixtures independently verify sign, reference separation and undefined behavior. Finite descriptive synthetic scenarios, not subject-population uncertainty.

Validation before publication: 41 full-suite tests passed, pipeline regeneration and independent --verify passed, scoped diff/checksum review and git diff --check passed. Workflow policy tests included; workflows and permissions unchanged. Hosted validation followed after pushing.

## 2026-11-25 — Independent baseline on paired flattened gaps

Run the existing fixed-height baseline on each paired noise realization after the same flattening. Report nominal and present-reference event metrics using identical baseline detections. Independently reconstruct each signal/detection/reference population; retain original prominence outputs. No tuning, real missing-value handling or clinical fall prediction.

Pre-publication validation: 43 full-suite tests passed; pipeline generation and independent --verify, scoped diff and checksum review, git diff --check passed. Existing workflow policy tests included; no permission/workflow changes. Hosted CI followed after publication.

## 2026-11-26 — Validate paired gap-summary inputs

Require explicit original/nominal/present F1 states: finite [0,1] or null. Reject corrupt, missing, nonfinite or out-of-range values before averaging; keep empty/undefined summaries explicit. Tests cover each field and malformed records, preventing fabricated finite summaries.

Pre-publication: 45 full-suite tests passed, regeneration and independent --verify, scoped diff/checksum review and git diff --check passed. Workflow policy tests included; no permission/workflow changes. Hosted validation followed after push.


## 2026-11-28 — Paired detector comparison

Prominence-minus-fixed-height F1 on identical flattened-gap noise realizations, separately against nominal/present reference events; signed descriptive ranges, direction counts and defined-pair counts. Noise seeds are not human participants; no population interval or detector selection. Added independent boundary/oracle tests. Full-suite and regenerated artifact checks are required before publication; actual counts and hosted checks are reported in the portfolio development log.

Pre-push evidence: 47 full-suite tests passed; pipeline generation and independent --verify passed; git diff --check passed. Generated primary data bytes remain unchanged. No clinical or population validation.


## 2026-11-29 — Paired conditional timing errors

Report paired prominence-minus-fixed-height timing MAE separately for nominal/present gap references. Matched-event sets may differ between detectors, so interpret with F1/miss/extra counts; undefined errors are not zeros. Independent boundary/oracle tests added. Actual full-suite/artifact validation recorded below before publication.

Pre-push evidence: 49 full-suite tests passed, pipeline generation and independent --verify passed, git diff --check passed. Primary generated data bytes unchanged; platform floating-point differences in diagnostics remain distinct from source changes.


## 2026-11-30 — Preserve matching cost and timing range

Exact rational accumulation of measured absolute errors preserves the secondary matching objective without floating sum overflow; statistics.mean keeps a representable timing MAE finite. Reject boolean timestamps/tolerance. This remains ordered one-to-one synthetic event evaluation, not participant validation. Independent analytic/boundary tests added. Full-suite and artifact validation recorded before publication.

Pre-push validation: 52 full tests passed; pipeline generation and independent --verify passed; git diff --check passed. Primary generated data bytes unchanged.


## 2026-12-01 — Shared-event timing comparison

Match both detectors independently, then intersect reference-event indices before comparing their timing errors on flattened-gap scenarios. Preserve per-detector matched counts and undefined disjoint cases; descriptive mean across predeclared noise realizations, not participant uncertainty. Existing own-match metrics and F1 remain visible. Independent analytic/oracle and boundary tests added. Full-suite/artifact evidence recorded before publication.

Pre-push evidence: 54 full-suite tests passed, pipeline generation and independent --verify passed, git diff --check passed. Primary generated input bytes unchanged.

## 2026-12-02

Added signed detected-minus-reference timing bias on the existing optimal matches; positive means late, null when no matches. No event reassignment or synthetic generator changes.

Next: retain predeclared comparisons; verify public release provenance before data integration.

Validation: 55 full-suite tests passed before publication; pipeline generation and independent --verify passed. Scoped diff and whitespace checks passed. Workflows unchanged; existing workflow policy tests passed. No real patient data, holdout tuning or clinical claims.

## 2026-12-03

Partition matched events into early, exactly aligned and late counts so cancelling signed timing biases remain interpretable. Existing optimal matches/tolerance unchanged. Primary synthetic generators/seeds unchanged.

Next: review model assumptions and documented public release provenance before integration.

Validation: 56 full-suite tests passed before publication. Generated artifacts and independent pipeline --verify matched; new analytic regression fixture passed. Scoped diff/whitespace checks and existing workflow policy tests passed. Workflows, action pins and permissions unchanged. No patient data, paid resources, tuning on holdout data or clinical validation claim.

## 2026-12-04

Validate direct generator inputs and representable sample counts before using RNG or allocating samples. Unsupported cadence, negative/bool noise and ambiguous jitter fail explicitly; primary valid generators unchanged.

Next: continue meaningful numerical/model checks and reviewed public-data prerequisites; no parameter/seed churn.

Validation: 57 full tests passed, including the new independent regression fixture(s). Pipeline generation and independent --verify passed before publication. Scoped source/test diff and whitespace checks passed; existing workflow policy tests passed. Workflows/pins/permissions unchanged. No seeds, scientific acceptance criteria, primary data or holdout sets changed; no clinical claim.
