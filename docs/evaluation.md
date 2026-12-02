# Evaluation protocol

## Primary study
Predict recorded glaucoma gaze behavior using measured visual fields and original stimuli. The primary endpoint will be fixed after auditing outcome availability, before model selection. Candidate endpoint: held-out participant mean next-fixation negative log likelihood, evaluated at matched sampling and conditioning.

## Comparators
- M0: normal-vision policy.
- M1: fixed impairment mask.
- M2: gaze-dependent sensory constraint, no learned disease-specific adaptation.
- M3: gaze-dependent constraint plus learned adaptation.
- M4: direct clinical-feature conditioning without an explicit renderer.

Match parameter budgets and available training observations where possible. Separate adaptation effects from architecture differences. Compare M3 vs M2 as primary and M3 vs M4 as mechanistic ablation.

## Metrics
Structure/function: masked pointwise MAE/RMSE, calibration, regional error.
Gaze: fixation likelihood, NSS, ScanMatch/MultiMatch with documented implementation.
Task: response time, detection rate, missed targets, collision count where observed.
System: frame rate, latency distribution and memory.

## Statistical design
Participant-level outer holdout; grouped inner model selection. Use leave-one-participant-out for small cohorts. Bootstrap participants rather than frames. Use paired differences and uncertainty intervals. Prespecify exclusion criteria and secondary multiplicity correction. Test held-out stimuli separately. Report effective sample sizes and failures. Avoid claiming clinical predictive validity from agent-only simulations. RP is a separate disease analysis, not a pooled glaucoma test.

## Acceptance gates
- No participant leakage or privileged inputs.
- Reproducible baseline and split manifest.
- Calibrated sensory model clearly distinguished from illustrative masks.
- Quantified uncertainty and negative results.
- Prospective independent validation before clinical claims.
