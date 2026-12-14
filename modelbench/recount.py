"""Recount recorded SEGO outcomes offline. This does not rerun private graders."""
import csv
import json
from collections import Counter, defaultdict
from pathlib import Path

root = Path(__file__).resolve().parent
layout = {
    "js-2026-12-04": (100, 2, ("1.0", "1.1")),
    "js-2026-12-05": (100, 2, ("1.0", "1.1", "1.2")),
    "mixed-2026-12-05": (70, 1, ("1.0", "1.1", "1.2")),
}

def require(condition, message):
    if not condition:
        raise SystemExit(message)

with (root / "runs.csv").open(encoding="utf-8", newline="") as source:
    groups = defaultdict(dict)
    for row in csv.DictReader(source):
        study, version = row["study"], row["version"]
        require(study in layout and version in layout[study][2], "Unknown group")
        key = row["task_id"], int(row["rep"])
        group = groups[study, version]
        require(key not in group, "Duplicate attempt")
        require(key[0] and row["outcome"], "Missing value")
        group[key] = row["outcome"]

summary = {}
js_tasks = None
for study, (count, repeats, versions) in layout.items():
    tasks = {task for task, rep in groups[study, versions[0]]}
    require(len(tasks) == count, "Task count mismatch")
    if study.startswith("js-"):
        require(js_tasks is None or js_tasks == tasks, "Different JavaScript tasks")
        js_tasks = tasks
    required = {(t, rep) for t in tasks for rep in range(1, repeats + 1)}
    summary[study] = {}
    for version in versions:
        rows = groups[study, version]
        require(set(rows) == required, "Missing or unmatched attempts")
        outcomes = Counter(rows.values())
        summary[study][version] = dict(attempts=len(rows), outcomes=dict(outcomes))
        print(study, version, str(outcomes["pass"]) + "/" + str(len(rows)))
expected = json.loads((root / "results.json").read_text(encoding="utf-8"))
require(expected["studies"] == summary, "Mismatch with results.json")
print("All recorded study counts agree.")
