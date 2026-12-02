# VisionWorld dataset links and acquisition guide

Start with the glaucoma gaze datasets and their paired visual field information, then the RP dataset for a separate experiment. Download data from the original providers, not from this repository. No raw patient data is hosted here.

## 1. Clinical visual function and imaging

| Dataset | Official access | Files / instructions | Purpose |
|---|---|---|---|
| Harvard-GF | [Hugging Face](https://huggingface.co/datasets/harvardairobotics/Harvard-GF) | [Dataset files](https://huggingface.co/datasets/harvardairobotics/Harvard-GF/tree/main/Dataset) · [Data description](https://huggingface.co/datasets/harvardairobotics/Harvard-GF/blob/main/ReadMe/data_description.txt) | OCT, RNFL and visual field total deviations |
| UWHVF | [Official repository](https://github.com/uw-biomedical-ml/uwhvf) | [alldata.json](https://github.com/uw-biomedical-ml/uwhvf/blob/master/alldata.json) · [CSV folder](https://github.com/uw-biomedical-ml/uwhvf/tree/master/CSV) · [Schema](https://github.com/uw-biomedical-ml/uwhvf/blob/master/schema.json) | Threshold and total deviation fields; field priors |
| GRAPE | [Figshare collection](https://springernature.figshare.com/collections/GRAPE_A_multi-modal_glaucoma_dataset_of_follow-up_visual_field_and_fundus_images_for_glaucoma_management/6406319/1) | Select individual records and download files from collection | Fundus and longitudinal visual fields |

UWHVF is a routine-care perimetry dataset, not necessarily a glaucoma-only cohort. Its documentation says field arrays are stored in right-eye orientation and empty matrix positions use 100; these must be masked, not treated as sensitivity. Published counts vary within the README; verify the downloaded version. Harvard-GF and related datasets require license review and deduplication before combining cohorts.

## 2. Human gaze and visual behavior — highest priority

| Dataset | Official access | Contents and acquisition |
|---|---|---|
| Crabb glaucoma eye movements | [Zenodo DOI](https://doi.org/10.5281/zenodo.1156863) · [Data paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC6005790/) | 44 glaucoma patients and 32 age-similar controls; video-viewing gaze records. Download from the DOI landing page; check access to original video stimuli and participant-linked VF values. |
| Asymmetrical glaucoma eye movements | [Zenodo files](https://zenodo.org/records/7761477) · [Data paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC10206150/) | AssymmetricalEyeMovementsDataset.zip (286.3 MB); raw and processed gaze from 15 patients under monocular viewing. Verify clinical linkage and image availability. |
| Real and simulated tunnel vision | [University of Tübingen download page](https://fdat.uni-tuebingen.de/records/5zmx4-y4w22) · [Persistent DOI](https://doi.org/10.57754/FDAT.5zmx4-y4w22) | Eye Tracking Data.zip (1.0 GB) and readme.txt; 8 RP participants and 8 controls with simulated tunnel vision, approximately 18,000 repeated trials. CC BY 4.0 as listed by provider. |
| COCO-Search18 / COCO-FreeView | [Official downloads](https://sites.google.com/view/cocosearch/home) · [EyeCogLab](https://you.stonybrook.edu/zelinsky/datasetscode/) | Healthy visual search/fixation data for general gaze pretraining. Follow the provider's non-redistribution terms. |

The two Zenodo glaucoma datasets are different cohorts. Do not assume full stimulus access or detailed paired perimetry until the archives are audited. Do not pool glaucoma and RP as equivalent diseases.

## 3. Interactive 3D scene datasets

| Dataset | Official access | Download / requirements |
|---|---|---|
| Habitat-Matterport 3D (HM3D) | [Dataset](https://aihabitat.org/datasets/hm3d/) · [Access application](https://matterport.com/habitat-matterport-3d-research-dataset) | [Official download instructions](https://github.com/facebookresearch/habitat-sim/blob/main/DATASETS.md#habitat-matterport-3d-research-dataset-hm3d) · [Provider archive list](https://github.com/matterport/habitat-matterport-3dresearch) |
| HM3D-Semantics | [Dataset](https://aihabitat.org/datasets/hm3d-semantics/) | Follow Habitat-Sim instructions for semantic annotations; use a small validation split for the prototype. |

HM3D requires acceptance of its access terms and provider credentials. Keep tokens out of code and Git. Habitat-Sim and OpenVisSim are software, not human datasets: [Habitat-Sim](https://github.com/facebookresearch/habitat-sim), [OpenVisSim paper](https://doi.org/10.1038/s41746-020-0242-6).

## 4. Acquisition sequence

1. Download both glaucoma gaze archives and inspect the accompanying documentation.
2. Confirm original stimulus availability, participant IDs, perimetry pairing, gaze coordinates and calibration.
3. Download UWHVF for the measured-field baseline; inspect the schema and orientation.
4. Acquire the RP archive for a separate real-versus-simulated impairment benchmark.
5. Acquire Harvard-GF and GRAPE for the structure–function phase.
6. Obtain COCO-Search18 for optional pretraining and HM3D access for the 3D phase.

Record accession/version, license, local path, SHA-256 checksum, acquisition date and audit status for each downloaded asset. Keep raw and processed data in ignored local directories. Some sources provide landing pages rather than durable direct file URLs; access and license conditions may change. The raw archives have not been downloaded or tested by this project.

Link documentation reviewed 2026-12-02. The Zenodo and Figshare pages could not be opened directly during this review; their source records are retained, and the Zenodo references are supported by associated data papers. File sizes are provider-reported, not measured locally.
