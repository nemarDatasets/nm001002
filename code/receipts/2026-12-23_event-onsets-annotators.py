"""nm001002 events.tsv vs the epileptologists' markings in figshare 20415867 Data.zip (receipt).

python 2026-12-23_event-onsets-annotators.py <nm001002 clone> <Data.zip> [<out dir>]

Reads only the paths given; with <out dir>, writes the events.tsv generated from the source there.
Prints per-subject statistics, no signal values.
"""

import hashlib
import io
import subprocess
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import scipy.io as sio

SFREQ = 1200.0
CLASSES = {0: "class_0", 1: "artifact", 2: "pathology_ied", 3: "physiology"}  # names used by the release
HALF = 0.1  # s, half-window of the amplitude check
clone, archive_path = Path(sys.argv[1]), Path(sys.argv[2])
out = Path(sys.argv[3]) if len(sys.argv) > 3 else None


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout


def peak_ratio(x: np.ndarray, channels: np.ndarray, times: np.ndarray) -> float:
    """Median over events of max |x| within +-HALF s of the time on the event channel, over the channel's median window max."""
    n = int(HALF * SFREQ)
    windows = np.abs(x[: x.shape[0] // (2 * n) * 2 * n]).reshape(-1, 2 * n, x.shape[1]).max(1)
    baseline = np.median(windows, axis=0)
    i = np.clip(np.round(times * SFREQ).astype(int), n, x.shape[0] - n)
    return float(np.median([np.abs(x[k - n : k + n, c]).max() / baseline[c] for k, c in zip(i, channels)]))


blob = archive_path.read_bytes()
print("nm001002 main:", git("rev-parse", "origin/main").strip())
print(f"Data.zip: md5 {hashlib.md5(blob).hexdigest()}, sha256 {hashlib.sha256(blob).hexdigest()}")
archive = zipfile.ZipFile(io.BytesIO(blob))
rows = []
for s in ("01", "02", "03"):
    mat = sio.loadmat(io.BytesIO(archive.read(f"Data/Dataset2/CC{s}.mat")), squeeze_me=True, struct_as_record=False,
                      variable_names=["bruzzone", "mitro"])
    ieeg = f"sub-{s}/ieeg/sub-{s}_task-ieeg"
    names = pd.read_csv(io.StringIO(git("show", f"origin/main:{ieeg}_channels.tsv")), sep="\t").name.to_numpy()
    released = pd.read_csv(io.StringIO(git("show", f"origin/main:{ieeg}_events.tsv")), sep="\t")
    x = mat["bruzzone"].bci2000.bipolar  # (samples, channels)
    payload = np.ascontiguousarray(x, dtype="<f4").tobytes()
    key = git("show", f"origin/main:{ieeg}_ieeg.eeg").strip().rsplit("/", 1)[-1]
    same_eeg = key == f"SHA256E-s{len(payload)}--{hashlib.sha256(payload).hexdigest()}.eeg"
    marks = []
    for annotator in ("bruzzone", "mitro"):
        assert np.array_equal(mat[annotator].bci2000.bipolar, x), f"CC{s}: {annotator} signal differs"
        events = mat[annotator].Events
        for detection, times, classes in (("automatic", events.autoIdx, events.autoClass),
                                          ("manual", events.manualIdx, events.manualClass)):
            for c, (t, k) in enumerate(zip(times, classes)):
                t, k = np.atleast_1d(t).astype(float), np.atleast_1d(k).astype(int)
                assert t.shape == k.shape and t.ndim == 1, f"CC{s} {annotator} {detection} channel {c}: {t.shape} {k.shape}"
                marks += [dict(onset=v, channel=c, trial_type=CLASSES[int(j)], annotator=annotator, detection=detection)
                          for v, j in zip(t, k)]
    marks = pd.DataFrame(marks)
    # release rule: onset = (floor(t) - 1) / 1200 for bruzzone (automatic -> auto_detector, manual -> bruzzone)
    b = marks[marks.annotator == "bruzzone"]
    rule = pd.DataFrame(dict(onset=((np.floor(b.onset) - 1) / SFREQ).round(6), channel=names[b.channel],
                             trial_type=b.trial_type, annotator=b.detection.map({"automatic": "auto_detector", "manual": "bruzzone"})))
    kept = rule[rule.onset >= 0]
    cols = ["onset", "channel", "trial_type", "annotator"]
    as_set = lambda d: sorted(map(tuple, d[cols].astype(str).to_numpy()))
    released_r = released.assign(onset=released.onset.round(6))
    auto_b, auto_m = (marks[(marks.annotator == a) & (marks.detection == "automatic")] for a in ("bruzzone", "mitro"))
    on_grid = np.allclose(auto_b.onset * SFREQ, np.round(auto_b.onset * SFREQ), atol=1e-6)
    generated = marks.assign(channel=names[marks.channel], duration=0.0).sort_values(
        ["onset", "annotator", "detection", "channel"], kind="stable")[["onset", "duration", "trial_type", "channel", "annotator", "detection"]]
    text = generated.to_csv(sep="\t", index=False, float_format="%.6f", lineterminator="\n")
    if out is not None:
        (out / f"sub-{s}_task-ieeg_events.tsv").write_text(text, "utf8")
    pr = (clone / f"{ieeg}_events.tsv").read_text("utf8")
    rows.append(dict(
        subject=f"sub-{s}", eeg_sha256_eq_source=same_eeg, released_rows=len(released),
        released_onset_max_s=f"{released.onset.max():.6f}",
        released_eq_rule=as_set(released_r) == as_set(kept), dropped_by_rule_t_lt_1s=int((rule.onset < 0).sum()),
        detector_events=len(auto_b), detector_on_1200Hz_grid=on_grid,
        t_range_s=f"{marks.onset.min():.3f}-{marks.onset.max():.3f}", recording_s=x.shape[0] / SFREQ,
        detector_times_bruzzone_eq_mitro=np.array_equal(auto_b.onset.to_numpy(), auto_m.onset.to_numpy()),
        detector_class_differs=int((auto_b.trial_type.to_numpy() != auto_m.trial_type.to_numpy()).sum()),
        manual_bruzzone=int(((marks.annotator == "bruzzone") & (marks.detection == "manual")).sum()),
        manual_mitro=int(((marks.annotator == "mitro") & (marks.detection == "manual")).sum()),
        peak_ratio_at_t=f"{peak_ratio(x, auto_b.channel.to_numpy(), auto_b.onset.to_numpy()):.2f}",
        peak_ratio_at_released_onset=f"{peak_ratio(x, b[b.detection == 'automatic'].channel.to_numpy(), np.maximum((np.floor(auto_b.onset) - 1) / SFREQ, 0)):.2f}",
        generated_rows=len(generated), pr_events_tsv_eq_generated=pr == text))

table = pd.DataFrame(rows).set_index("subject").T
print("\n| field | " + " | ".join(table.columns.astype(str)) + " |\n|---|" + "---|" * table.shape[1])
for field, values in table.iterrows():
    print(f"| {field} | " + " | ".join(str(v) for v in values) + " |")
