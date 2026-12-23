# events.tsv: onsets in seconds; detector events classed per epileptologist

**Claim.** On `main`, every `events.tsv` onset is (floor(t) - 1) / 1200 s of a source event time t that is in seconds, so all onsets lie below 0.4 s, and the 3 events with t < 1 s are missing. The rows labelled `auto_detector` carry the class that epileptologist bruzzone gave each detector event; the other epileptologist's (mitro) classes and manual marks are absent. This PR writes every source event at t seconds, once per epileptologist with their class.

**Source.**
- figshare 10.6084/m9.figshare.20415867.v1 `Data.zip` (MD5 equal to the figshare listing `90208e4067fa6e7be5d99e6e8026042f`), `Data/Dataset2/CC01`-`CC03.mat`: structs `bruzzone` and `mitro` ("markings from epileptologists", `Data/Dataset2/ReadMe.txt`), each with `bci2000.bipolar` (signal) and `Events.autoIdx`/`autoClass` (detected events) and `manualIdx`/`manualClass` (manually identified events), one cell per channel; classes 1 artifact, 2 pathology, 3 physiology.
- The authors' GUI (github longse4/artifactClassification at 0e4fdf5, `GUI/SpikeDetection.m`) plots the signal against `(0:NSamples-1)./fs`, i.e. seconds, stores manual marks as click positions on that axis (`ginput`) and matches detector markers to clicks on the same axis.
- nm001002 `main` at bc634de75f6fc17c1ed704d105a4bb038c483eab: the git-annex key of each `sub-*/ieeg/*_ieeg.eeg`, each `*_channels.tsv` and `*_events.tsv`. No annexed content was downloaded.

**Method** (`2026-12-23_event-onsets-annotators.py`, SciPy `loadmat`, NumPy, pandas).
- `eeg_sha256_eq_source`: the source `bipolar` matrix as little-endian float32, samples x channels, has the size and SHA256 of the `.eeg` annex key, so source times index the released recording directly and channel `c` of the source is row `c` of `channels.tsv`.
- `released_eq_rule`: the released rows equal, as a multiset of (onset rounded to 1e-6 s, channel, trial_type, annotator), the bruzzone events mapped by onset = (floor(t) - 1) / 1200 (detected -> `auto_detector`, manual -> `bruzzone`), keeping onsets >= 0; `dropped_by_rule_t_lt_1s` counts the events this rule makes negative.
- `detector_on_1200Hz_grid`: t x 1200 is an integer (tolerance 1e-6) for every detected event; `t_range_s` spans all source events.
- `peak_ratio_*`: for each detected event, max |signal| within +-0.1 s of the time on its channel, divided by the channel's median of the same maximum over consecutive 0.2 s windows; median over events, at t and at the released onset.
- `detector_times_bruzzone_eq_mitro`, `detector_class_differs`: the two structs' detected events, compared in stored order.
- `generated_rows`, `pr_events_tsv_eq_generated`: rows written by this PR (one per source event and struct: onset t with 6 decimals, duration 0, `trial_type` with the release's class names, `annotator` = struct, `detection` = automatic or manual) and byte equality with the PR's `events.tsv`.

**Result.**

| field | sub-01 | sub-02 | sub-03 |
|---|---|---|---|
| eeg_sha256_eq_source | True | True | True |
| released_rows | 361 | 657 | 1384 |
| released_onset_max_s | 0.396667 | 0.398333 | 0.398333 |
| released_eq_rule | True | True | True |
| dropped_by_rule_t_lt_1s | 0 | 2 | 1 |
| detector_events | 361 | 645 | 1362 |
| detector_on_1200Hz_grid | True | True | True |
| t_range_s | 2.388-479.475 | 0.543-479.255 | 0.487-479.649 |
| recording_s | 480.0 | 480.0 | 480.0 |
| detector_times_bruzzone_eq_mitro | True | True | True |
| detector_class_differs | 88 | 159 | 632 |
| manual_bruzzone | 0 | 14 | 23 |
| manual_mitro | 109 | 0 | 0 |
| peak_ratio_at_t | 3.35 | 3.31 | 4.20 |
| peak_ratio_at_released_onset | 0.95 | 0.99 | 0.91 |
| generated_rows | 831 | 1304 | 2747 |
| pr_events_tsv_eq_generated | True | True | True |

**Coverage.** 3 of 3 participants, 3 of 3 `.eeg` annex keys, 3 of 3 `events.tsv`, every detected and manual event of both structs.
