# VisionWorld

**[Dataset download links and acquisition guide](data/DATASETS.md)**

## A patient-conditioned digital twin of human visual function using interactive 3D environments and embodied AI

**Status:** Research proposal and initial software scaffold. Not a validated digital twin, diagnostic device or therapeutic system.

## Abstract

Ophthalmic AI primarily interprets ocular images and predicts disease. Clinical measurements such as perimetry, OCT and visual acuity do not fully explain how patients navigate, search for objects or compensate for visual impairment in daily life. VisionWorld proposes a modular computational framework linking clinical visual function to gaze-dependent perception and human-like behavior in interactive environments.

The central hypothesis is that a disease-conditioned agent with learned compensatory behavior can predict observed human visual behavior better than conventional impairment simulation alone. Initial experiments will focus on glaucoma, with retinitis pigmentosa (RP) as a distinct secondary validation setting. Public datasets will support modular development; a prospective paired cohort will be required to establish individual-level predictive validity.

## Research gap and significance

Existing structure–function models, gaze-contingent simulators and embodied agents address separate parts of the problem. A visually convincing simulation is not evidence that it reproduces subjective experience or functional disability. The proposed contribution is a clinically grounded, quantitatively evaluated perception–action loop, not 3D rendering by itself.

## Research questions

1. Can measured or imaging-estimated visual sensitivity improve prediction of human gaze and task performance?
2. Does explicit physiological conditioning outperform direct clinical-feature conditioning?
3. Does learning compensatory behavior improve prediction beyond fixed and gaze-dependent impairment models?
4. Can the model generalize to held-out participants, scenes and disease severities?
5. Do simulation-derived features provide incremental information beyond conventional clinical measurements?

## Hypotheses and objectives

- H1: OCT and retinal imaging can estimate spatial visual field dysfunction with calibrated uncertainty.
- H2: Clinically conditioned sensory constraints improve behavioral prediction compared with normal-vision and fixed-mask agents.
- H3 (primary): Disease-specific adaptation improves held-out human behavioral prediction relative to a gaze-dependent agent without such adaptation.
- H4: Simulation-derived features improve prediction of real functional outcomes when paired clinical and behavioral observations are available.
- H5: A shared architecture can accommodate different diseases, with disease-specific physiological calibration.

## Architecture

```mermaid
flowchart TD
    A[OCT and clinical measurements] --> B[Clinical encoder]
    B --> C[Spatial sensitivity and uncertainty]
    D[Interactive 3D world] --> E[Physiological perception engine]
    C --> E
    E --> F[Disease-conditioned behavioral agent]
    G[Human gaze and task observations] --> F
    F -->|Gaze and movement| D
    F -->|Updated gaze| E
    F --> H[Functional behavior evaluation]
    G --> H
```

1. **Clinical encoder:** Start with measured perimetry; later evaluate OCT/RNFL/GCIPL and fundus-based estimators using conventional models and pretrained vision encoders.
2. **Perception engine:** Map visual sensitivity to gaze-centered sensory constraints, incorporating eccentricity, contrast, uncertainty and binocular integration where supported. Perimetric dB values are not pixel opacity.
3. **World engine:** Use controlled mesh-based scenes and Habitat-Sim before testing generative world models or Gaussian splatting. Keep geometry, object placements and lighting reproducible.
4. **Behavioral agent:** Learn gaze and task-specific action policies from human observations using imitation learning or sequence models. No privileged unmodified images, hidden target locations or ground-truth depth during inference unless explicitly available to the modeled observer.
5. **Evaluation:** Compare observed human and simulated scanpaths, search outcomes and navigation behavior using held-out participants. Synthetic environments without human observations support exploratory experiments only.

## Public research resources

| Resource | Role | Access |
|---|---|---|
| Harvard-GF | OCT and visual field structure–function modeling | [Dataset](https://huggingface.co/datasets/harvardairobotics/Harvard-GF) |
| UWHVF | Longitudinal perimetry and sensitivity patterns | [Repository](https://github.com/uw-biomedical-ml/uwhvf) |
| GRAPE | Additional fundus and visual field modeling | [Data collection](https://springernature.figshare.com/collections/GRAPE_A_multi-modal_glaucoma_dataset_of_follow-up_visual_field_and_fundus_images_for_glaucoma_management/6406319/1) |
| Crabb glaucoma eye-tracking | Glaucoma and control gaze behavior | [Zenodo](https://doi.org/10.5281/zenodo.1156863) |
| Asymmetrical glaucoma | Within-person inter-eye behavioral comparison | [Zenodo](https://doi.org/10.5281/zenodo.7761477) |
| Real and simulated tunnel vision | RP and simulated-impairment comparison | [Tübingen](https://fdat.uni-tuebingen.de/records/5zmx4-y4w22) |
| COCO-Search18 | General visual search pretraining | [Paper/code](https://github.com/cvlab-stonybrook/Scanpath_Prediction) |
| HM3D / Habitat-Sim | Interactive environments | [HM3D](https://aihabitat.org/datasets/hm3d/) / [Simulator](https://github.com/facebookresearch/habitat-sim) |
| OpenVisSim | Gaze-dependent impairment baseline | [Paper](https://doi.org/10.1038/s41746-020-0242-6) |

Raw files, licenses, original stimuli, participant identifiers, cross-cohort overlap and exact paired variables must be audited before use. These datasets are not one linked cohort. Do not join unrelated participants or combine RP and glaucoma as interchangeable disease models.

## Experimental plan

| Experiment | Objective | Evaluation |
|---|---|---|
| E1 | Imaging-to-visual field prediction | Pointwise MAE/RMSE, calibration, regional error |
| E2 | Disease-conditioned gaze prediction | Held-out fixation likelihood, NSS, ScanMatch/MultiMatch |
| E3 | Real vs simulated impairment and behavioral compensation | Participant-level search error, response time, gaze distribution agreement |
| E4 | Generalization to novel interactive environments | Scene-level holdout, task performance, robustness and latency |
| E5 | Incremental clinical predictive value | Comparison with clinical-only models on paired data; defer if insufficient |

Primary comparison: adaptive disease-conditioned model (M3) versus gaze-dependent model without learned adaptation (M2). Additional baselines: normal vision (M0), static impairment (M1), and direct clinical-feature conditioning without an explicit renderer (M4). Match model capacity and training data when possible. Select and preregister the primary endpoint after the data audit, before outcome-driven model selection. Use participant-level splits, nested model selection, participant bootstrap confidence intervals and repeated-measures analysis. Report negative results and uncertainty.

## Implementation and milestones

| Months | Deliverable |
|---|---|
| 1–2 | Literature review, access/licensing audit, data schema and preregistration |
| 2–3 | Measured-field baseline and structure–function encoder |
| 3–4 | Calibrated gaze-dependent renderer and unit tests |
| 4–6 | Human gaze prediction and compensation models |
| 6–8 | Integration with interactive 3D environments |
| 8–10 | Baseline comparisons, held-out evaluation and ablations |
| 10–12 | Generalization experiments, reproducible release and manuscript |

The first minimum viable study should use the glaucoma eye-tracking data and measured visual fields, if pairing and stimuli permit. Test whether a physiological representation improves gaze prediction before investing in full 3D infrastructure. RP comparisons are a separate secondary experiment.

## Prospective translation

A later pilot may recruit approximately 50 glaucoma patients and 25 age-matched controls, subject to power calculation, ethics approval and feasibility. Obtain bilateral perimetry, OCT, acuity, contrast sensitivity, gaze/head trajectories and standardized VR task outcomes. Compare prospectively generated predictions with observed patient performance in unseen tasks.

Long-term applications include functional assessment, personalized rehabilitation, adaptive low-vision augmentation, exploratory clinical trial endpoints and visual prosthesis research. Treatment-effect simulation requires longitudinal causal validation.

## Repository layout

See [architecture](docs/architecture.md), [data plan](docs/data_plan.md), [evaluation protocol](docs/evaluation.md), and [roadmap](docs/roadmap.md). The initial scaffold uses a minimal Python package; advanced modules are planned, not trained or implemented.

## Limitations and ethics

Public cohorts are small at the participant level; clinical, behavioral and environmental datasets are incompletely paired. Perimetry samples only part of the visual field and does not determine subjective perception. Disease adaptation, binocular compensation and cognitive factors cannot be inferred reliably from anatomy alone. Generated scenes may be spatially inconsistent. No clinical utility, therapeutic efficacy or individual perceptual fidelity is claimed at this stage. Respect dataset licenses and do not commit patient data or credentials.

## References

- Jones PR et al. Seeing other perspectives: evaluating the use of virtual and augmented reality to simulate visual impairments. npj Digital Medicine (2020). https://doi.org/10.1038/s41746-020-0242-6
- Crabb glaucoma eye-tracking data: https://doi.org/10.5281/zenodo.1156863
- Asymmetrical glaucoma gaze data: https://doi.org/10.5281/zenodo.7761477
- Real and simulated tunnel vision data: https://doi.org/10.57754/FDAT.5zmx4-y4w22
- Yang Z et al. Predicting Goal-Directed Human Attention Using Inverse Reinforcement Learning. CVPR (2020). https://arxiv.org/abs/2005.14310
- Ramakrishnan SK et al. Habitat-Matterport 3D Dataset: 1000 Large-scale 3D Environments for Embodied AI. NeurIPS (2021). https://arxiv.org/abs/2109.08238
