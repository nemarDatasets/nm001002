# Intracranial EEG Data for Artifact Classification

## What this dataset is

Dataset 2 (DS2) of Long et al., 'Intracranial Artifact Classification for Cognitive Neuroscience Research Applications' (NeuroImage 2023): 8 minutes of continuous stereotactic EEG from each of three patients at the University of Florida, recorded during a visual search task, sampled at 1200 Hz and re-referenced by the authors to a bipolar montage (channel names are contact pairs). Derived data, because of the bipolar re-referencing.


## Citation and contact

Sarah Long. "Data for artifactClassification". https://figshare.com/articles/dataset/Data_for_artifactClassification/20415867/1 (doi:10.6084/m9.figshare.20415867.v1). This deposit is a signal-identical BIDS conversion of that release.

## Source and license

- Source record: https://figshare.com/articles/dataset/Data_for_artifactClassification/20415867 (doi:10.6084/m9.figshare.20415867.v1)
- License on the source record: CC BY 4.0
- Paper: https://doi.org/10.1016/j.neuroimage.2023.119961
- Code: https://github.com/longse4/artifactClassification

## Conversion for NEMAR

The three participant recordings were written to BrainVision without filtering or resampling.

## Known limitations

- A fourth recording in the first conversion (`sub-04`) was the acquisition software's `TestSubject.dat` example file, not a participant, and has been removed.
- Dataset 1 of the paper (3-second labelled segments from Brno and Mayo Clinic) is not part of this dataset.
- Electrode coordinates are not provided by the source (`n/a`). No participant demographics are provided.

## Ethics

> We collected dataset 2 (DS2) at the University of Florida (UF) Neuromedicine Hospital with approval from the UF’s Institutional Review Board and in accordance with The Code of Ethics of the World Medical Association (Declaration of Helsinki) for experiments involving humans.

Source of this statement: Long et al. 2023, doi:10.1016/j.neuroimage.2023.119961 (PMC10461234), checked verbatim on 2026-11-28.

## How to cite

Cite the figshare record (doi:10.6084/m9.figshare.20415867.v1) and Long et al., NeuroImage 2023, doi:10.1016/j.neuroimage.2023.119961.

## Licence and ethics status (2026-12-02)

- Licence recorded for this deposit: CC-BY-4.0 (matching the open licence stated by the source record).
- Ethics approvals recorded in dataset_description.json: We collected dataset 2 (DS2) at the University of Florida (UF) Neuromedicine Hospital with approval from the UF’s Institutional Review Board and in accordance with The Code of Ethics of the World Medical Association (Declaration of Helsinki) for experiments involving humans..

## At a glance

- 3 participant(s); task(s): ieeg (conversion is signal-identical; details in Conversion above).

## File layout

- `dataset_description.json`: BIDS dataset metadata, source citation, license, and ethics approval.
- `README.md`: dataset overview, conversion notes, known limitations, ethics, and file layout.
- `CHANGES`: release version history.
- `LICENSE`: CC-BY-4.0 license text.
- `participants.tsv`: participant list (3 participants: `sub-01`, `sub-02`, `sub-03`).
- `sub-01/ieeg/` .. `sub-03/ieeg/`: 3 continuous bipolar stereo-EEG BrainVision recordings (1200 Hz; 88, 89, and 95 SEEG channels) with `*_ieeg.json`, `*_channels.tsv`, `*_events.tsv`, `*_electrodes.tsv`, and `*_coordsystem.json`.
