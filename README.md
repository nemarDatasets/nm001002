[![DOI](https://img.shields.io/badge/DOI-10.82901%2Fnemar.nm001002-blue)](https://doi.org/10.82901/nemar.nm001002)

# Intracranial EEG Data for Artifact Classification

## What this dataset is

Dataset 2 (DS2) of Long et al., 'Intracranial Artifact Classification for Cognitive Neuroscience Research Applications' (NeuroImage 2023), originally released on Figshare under the title *Data for artifactClassification*: 8 minutes (480.0 s) of continuous stereotactic EEG (SEEG) from each of three patients (`sub-01`, `sub-02`, `sub-03`) at the University of Florida Neuromedicine Hospital, recorded during a visual search task, sampled at 1200.0 Hz (`g.HIamp`, Guger Technologies) and re-referenced by the source authors to a bipolar montage (channel names are contact pairs). `DatasetType` is `derivative` because of the bipolar re-referencing.

## Citation and contact

Sarah Long. "Data for artifactClassification". https://figshare.com/articles/dataset/Data_for_artifactClassification/20415867/1 (doi:10.6084/m9.figshare.20415867.v1). This deposit is a signal-identical BIDS conversion of that release.

## Source and license

- Source record: https://figshare.com/articles/dataset/Data_for_artifactClassification/20415867 (doi:10.6084/m9.figshare.20415867.v1)
- License on the source record: CC BY 4.0 (`CC-BY-4.0`)
- Paper: https://doi.org/10.1016/j.neuroimage.2023.119961
- Code: https://github.com/longse4/artifactClassification

## Conversion for NEMAR

The three participant recordings were written to BrainVision (`IEEE_FLOAT_32`) without filtering, re-referencing, or resampling beyond the source authors' bipolar montage.

## Known limitations

- A fourth recording in the first conversion (`sub-04`) was the acquisition software's `TestSubject.dat` example file, not a participant, and was excluded from the release.
- Dataset 1 of the paper (3-second labelled segments from Brno and Mayo Clinic) is not part of this dataset.
- Electrode coordinates (`x`, `y`, `z`, `size`) are not provided by the source (`n/a`; `iEEGCoordinateSystem: "Other"`, `iEEGCoordinateUnits: "n/a"`).
- No participant demographics (`participants.tsv` lists `participant_id` only), no session subdirectories (`0` sessions), and no `scans.tsv` file and no processing-script, sourcedata, or derivative directories are present.
- `task-ieeg` is a placeholder BIDS task label used during conversion because the source files do not encode a task label; the visual search task identity comes from the associated paper for DS2.

## Ethics

> We collected dataset 2 (DS2) at the University of Florida (UF) Neuromedicine Hospital with approval from the UF’s Institutional Review Board and in accordance with The Code of Ethics of the World Medical Association (Declaration of Helsinki) for experiments involving humans.

Source of this statement: Long et al. 2023, doi:10.1016/j.neuroimage.2023.119961 (PMC10461234), checked verbatim on 2026-11-28.

## How to cite

Cite the figshare record ("Data for artifactClassification", doi:10.6084/m9.figshare.20415867.v1) and Long et al., NeuroImage 2023, doi:10.1016/j.neuroimage.2023.119961.

## Licence and ethics status

- Licence recorded for this deposit: CC-BY-4.0 (matching the open licence stated by the source record).
- Ethics approvals recorded in `dataset_description.json`: We collected dataset 2 (DS2) at the University of Florida (UF) Neuromedicine Hospital with approval from the UF’s Institutional Review Board and in accordance with The Code of Ethics of the World Medical Association (Declaration of Helsinki) for experiments involving humans.

## At a glance

- **Subjects / sessions / recordings:** 3 participants (`sub-01`, `sub-02`, `sub-03`), 0 sessions, 3 continuous BrainVision `ieeg` recordings (`task-ieeg`).
- **Sampling rate and duration:** 1200.0 Hz across all 3 recordings; 480.0 s per recording, total recording duration 1440.0 s (0.4000 hours).
- **Per-recording channels and events:**
  - `sub-01`: 95 SEEG channels (89 `good`, 6 `bad`); 831 event rows (`annotator`: `bruzzone`, `mitro`; `detection`: `automatic`, `manual`, including `mitro`'s 109 manual events).
  - `sub-02`: 88 SEEG channels (81 `good`, 7 `bad`); 1304 event rows (`annotator`: `bruzzone`, `mitro`; `detection`: `automatic`, `manual`).
  - `sub-03`: 89 SEEG channels (66 `good`, 23 `bad`); 2747 event rows (`annotator`: `bruzzone`, `mitro`; `detection`: `automatic`, `manual`).
  - **Total events:** 4882 rows across 3 `*_events.tsv` files (`onset`, `duration`, `trial_type`, `channel`, `annotator`, `detection`).

## File layout

- `dataset_description.json`: BIDS dataset metadata, source citation, license, and ethics approval.
- `README.md`: dataset overview, conversion notes, known limitations, ethics, and file layout.
- `CHANGES`: release version history.
- `LICENSE`: CC-BY-4.0 license text.
- `participants.json`: column definitions for `participants.tsv`.
- `participants.tsv`: participant list (3 participants: `sub-01`, `sub-02`, `sub-03`).
- `task-ieeg_events.json`: sidecar describing `onset`, `duration`, `trial_type`, `channel`, `annotator` (`bruzzone`, `mitro`), and `detection` (`automatic`, `manual`).
- `sub-01/ieeg/` .. `sub-03/ieeg/`: 3 continuous bipolar SEEG BrainVision recordings with `sub-XX_task-ieeg_ieeg.{vhdr,vmrk,eeg}`, `sub-XX_task-ieeg_ieeg.json`, `sub-XX_task-ieeg_channels.tsv`, `sub-XX_task-ieeg_events.tsv`, `sub-XX_electrodes.tsv`, and `sub-XX_coordsystem.json`.

## Event annotations and known omissions (v1.0.12)

- **Two independent epileptologists:** `events.tsv` includes markings from both source annotators (`bruzzone` and `mitro`, stored in the `annotator` column), including `mitro`'s 109 manually added events in `sub-01`.
- **Detection method:** the `detection` column separates `automatic` (detector-proposed events, rated independently by both epileptologists) from `manual` (events added by hand).
- **Onsets and previously missing events:** all event onsets are in seconds (fixing an earlier bug that stored `(floor(t) - 1) / 1200` s and dropped 3 events with `t < 1 s`: 2 in `sub-02` and 1 in `sub-03`).
- **`class_0`:** events assigned class `0` in the source `.mat` struct; the source `ReadMe.txt` only documents classes `1` (artifact), `2` (pathology), and `3` (physiology), so `class_0` is retained as unclassified.
- **Channel anatomical labels and SOZ flags:** the source `.mat` files (`CC01.mat`–`CC03.mat`) also contain `anat_mapping` (anatomical labels) and `bipolarSOZ` (1 = SOZ, 0 = not SOZ) fields, which are left out of the BIDS channel/electrode tables in this release.
