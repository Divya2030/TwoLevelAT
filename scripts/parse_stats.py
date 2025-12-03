import os
import json
import re

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
RESULTS = os.path.join(ROOT, "results")

OUTPUT_JSON = os.path.join(ROOT, "results.json")

patterns = {
    "lookups":      r"TwoLevelAT\.lookups\s+([0-9\.]+)",
    "mispreds":     r"TwoLevelAT\.mispreds\s+([0-9\.]+)",
    "correct":      r"TwoLevelAT\.correct\s+([0-9\.]+)",
    "cond":         r"TwoLevelAT\.cond_branches\s+([0-9\.]+)",
    "updates":      r"TwoLevelAT\.updates\s+([0-9\.]+)",
    "accuracy":     r"TwoLevelAT\.accuracy\s+([0-9\.]+)"
}

all_results = {}

for bench in os.listdir(RESULTS):
    stats_file = os.path.join(RESULTS, bench, "stats.txt")
    if not os.path.isfile(stats_file):
        continue

    with open(stats_file) as f:
        txt = f.read()

    entry = {}
    for key, pat in patterns.items():
        m = re.search(pat, txt)
        entry[key] = float(m.group(1)) if m else None

    all_results[bench] = entry

# Write results.json
with open(OUTPUT_JSON, "w") as f:
    json.dump(all_results, f, indent=4)

print(json.dumps(all_results, indent=4))
print(f"\nSaved → {OUTPUT_JSON}")

