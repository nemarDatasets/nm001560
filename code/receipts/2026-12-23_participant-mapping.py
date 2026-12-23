"""nm001560 block labels vs participants: shared digitisation and acquisition date (receipt).

python 2026-12-23_participant-mapping.py <nm001560 clone>

Reads only the path given (git-tracked sidecars). Prints labels and counts, no coordinates, dates or signal values.
"""

import json
import subprocess
import sys
from pathlib import Path

import pandas as pd

clone = Path(sys.argv[1])


def git(*args: str) -> str:
    return subprocess.run(["git", "-C", str(clone), *args], capture_output=True, text=True, check=True).stdout.strip()


print("nm001560 HEAD:", git("rev-parse", "HEAD"), "| origin/main:", git("rev-parse", "origin/main"))
participants = pd.read_csv(clone / "participants.tsv", sep="\t", dtype=str)
labels = participants.participant_id.tolist()
digitisation, date, time, key = {}, {}, {}, {}
for label in labels:
    coords = json.loads((clone / label / "meg" / f"{label}_coordsystem.json").read_text("utf8"))
    digitisation[label] = json.dumps([coords["HeadCoilCoordinates"], coords["AnatomicalLandmarkCoordinates"]], sort_keys=True)
    scans = pd.read_csv(clone / label / f"{label}_scans.tsv", sep="\t")
    assert len(scans) == 1, f"{label}: {len(scans)} scans"
    date[label], time[label] = scans.acq_time[0][:10], scans.acq_time[0]
    key[label] = git("cat-file", "-p", f"HEAD:{label}/{scans.filename[0]}").rsplit("/", 1)[-1]

groups: dict[str, list[str]] = {}
for label in labels:
    groups.setdefault(digitisation[label], []).append(label)
dates_per_group = [len({date[label] for label in group}) for group in groups.values()]
groups_per_date = pd.Series({d: len({digitisation[label] for label in labels if date[label] == d}) for d in set(date.values())})
print(f"labels {len(labels)}, distinct .fif annex keys {len(set(key.values()))}, distinct acquisition times {len(set(time.values()))}")
print(f"distinct digitisations {len(groups)}, distinct acquisition dates {len(set(date.values()))}")
print(f"digitisations spanning one date: {sum(n == 1 for n in dates_per_group)}/{len(groups)}; dates with one digitisation: {(groups_per_date == 1).sum()}/{len(groups_per_date)}")
consecutive = sum([int(x[4:]) for x in g] == list(range(16 * i + 1, 16 * i + 17)) for i, g in enumerate(groups.values()))
print(f"groups of 16 consecutive labels sub-(16k+1)..sub-(16k+16): {consecutive}/{len(groups)}")
mapping = {label: i for i, group in enumerate(groups.values(), 1) for label in group}
print(f"participants.tsv participant = digitisation group (numbered in label order): "
      f"{sum(int(p) == mapping[label] for label, p in zip(labels, participants.participant))}/{len(labels)}")
print("\n| participant | labels | blocks | acquisition dates | digitisations | acquisition times |\n|---|---|---|---|---|---|")
for i, group in enumerate(groups.values(), 1):
    print(f"| {i} | {group[0]}..{group[-1]} | {len(group)} | {len({date[x] for x in group})} | 1 | {len({time[x] for x in group})} |")
