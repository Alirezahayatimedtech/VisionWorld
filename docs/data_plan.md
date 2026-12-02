# Dataset acquisition and governance

**[Dataset download links and acquisition guide](../data/DATASETS.md)**

| Dataset | Expected role | Audit before use |
|---|---|---|
| [Harvard-GF](https://huggingface.co/datasets/harvardairobotics/Harvard-GF) | OCT to VF | license, participant IDs, duplicates, VF units |
| [UWHVF](https://github.com/uw-biomedical-ml/uwhvf) | field priors | test patterns, longitudinal IDs |
| [GRAPE](https://springernature.figshare.com/collections/GRAPE_A_multi-modal_glaucoma_dataset_of_follow-up_visual_field_and_fundus_images_for_glaucoma_management/6406319/1) | external structure/function evaluation | linkage, cohort independence |
| [Crabb gaze](https://doi.org/10.5281/zenodo.1156863) | primary glaucoma feasibility | stimulus availability, gaze/VF pairing, calibration |
| [Asymmetrical glaucoma](https://doi.org/10.5281/zenodo.7761477) | within-person analysis | eye laterality, stimulus IDs, matching |
| [Tunnel vision](https://fdat.uni-tuebingen.de/records/5zmx4-y4w22) | secondary RP experiment | participant count, trials, conditions and task reconstruction |
| [COCO-Search18](https://github.com/cvlab-stonybrook/Scanpath_Prediction) | general gaze pretraining | image rights, splits |
| [HM3D](https://aihabitat.org/datasets/hm3d/) | 3D scenes | access agreement, scene split |

No raw data has been downloaded or audited. Public accessibility does not imply unrestricted redistribution. Keep source-specific licenses and accession versions in a local manifest. Do not redistribute restricted data or patient identifiers. Do not join separate cohorts at the individual level.

## Canonical records
- Participant: source, pseudonymous ID, diagnosis, age if available.
- Eye/exam: participant ID, laterality, test date or visit index, perimetry pattern, sensitivity units, sample coordinates, values and valid flags.
- Trial: participant ID, stimulus ID, condition, task, eye condition, timestamps, outcomes.
- Gaze: trial ID, time in seconds, coordinates, coordinate space, validity, display calibration.
- Scene: source, scene ID, split, license, camera geometry.

## Acquisition gates
Verify original stimuli and paired fields before starting the primary study. Document missingness, duplicate hashes, cohort overlaps, coordinate transforms, eligibility and exclusions. Split by participant before fitting preprocessing. Fit calibration using training data only. Keep both eyes and all visits of each participant within one split.
