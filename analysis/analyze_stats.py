#!/usr/bin/env python3
import re
import json
import matplotlib.pyplot as plt

STATS_FILE = "m5out/stats.txt"

# -----------------------------
# Helper to read stats.txt
# -----------------------------
def read_stats(path):
    stats = {}
    with open(path, "r") as f:
        for line in f:
            line = line.strip()
            if line.startswith("#") or line == "" or line.startswith("----------"):
                continue
            parts = line.split()
            if len(parts) >= 2:
                name = parts[0]
                val = parts[1]
                # Remove trailing characters like %
                val = val.replace("%", "")
                try:
                    stats[name] = float(val)
                except ValueError:
                    pass
    return stats

# -----------------------------
# Load stats
# -----------------------------
stats = read_stats(STATS_FILE)

# Required fields
fields = [
    "TwoLevelAT.lookups",
    "TwoLevelAT.updates",
    "TwoLevelAT.mispreds",
    "TwoLevelAT.correct",
    "TwoLevelAT.cond_branches",
    "TwoLevelAT.accuracy",
    "simInsts",
    "simTicks",
]

missing = [f for f in fields if f not in stats]
if missing:
    print("❌ Missing stats:", missing)
    print("Make sure your predictor registered stats correctly.")
    exit(1)

# -----------------------------
# Compute IPC
# -----------------------------
ipc = stats["simInsts"] / stats["simTicks"]

# -----------------------------
# Print a summary
# -----------------------------
print("\n==================== RESULTS SUMMARY ====================\n")
print(f"Total Lookups:        {stats['TwoLevelAT.lookups']}")
print(f"Total Updates:        {stats['TwoLevelAT.updates']}")
print(f"Conditional Branches: {stats['TwoLevelAT.cond_branches']}")
print(f"Mispredictions:       {stats['TwoLevelAT.mispreds']}")
print(f"Correct Predictions:   {stats['TwoLevelAT.correct']}")
print(f"Accuracy:             {stats['TwoLevelAT.accuracy']:.2f}%")

print(f"\nSimInsts: {stats['simInsts']}")
print(f"SimTicks: {stats['simTicks']}")
print(f"IPC:      {ipc:.4f}")
print("\n==========================================================\n")

# ---------------------------------------------------------
#   SAVE RESULTS TO JSON
# ---------------------------------------------------------
data = {
    "lookups": stats["TwoLevelAT.lookups"],
    "updates": stats["TwoLevelAT.updates"],
    "cond_branches": stats["TwoLevelAT.cond_branches"],
    "mispreds": stats["TwoLevelAT.mispreds"],
    "correct": stats["TwoLevelAT.correct"],
    "accuracy": stats["TwoLevelAT.accuracy"],
    "simInsts": stats["simInsts"],
    "simTicks": stats["simTicks"],
    "IPC": ipc,
}
with open("results.json", "w") as f:
    json.dump(data, f, indent=4)

print("Saved JSON → results.json")

# ---------------------------------------------------------
#   GRAPHS
# ---------------------------------------------------------

# Accuracy
plt.figure(figsize=(6,4))
plt.bar(["Accuracy"], [stats["TwoLevelAT.accuracy"]])
plt.ylabel("Accuracy (%)")
plt.title("TwoLevelAT Prediction Accuracy")
plt.savefig("accuracy.png")
print("Saved → accuracy.png")

# Mispreds
plt.figure(figsize=(6,4))
plt.bar(["Mispreds", "Correct"], [stats["TwoLevelAT.mispreds"], stats["TwoLevelAT.correct"]])
plt.ylabel("Count")
plt.title("Correct vs Mispredictions")
plt.savefig("mispreds.png")
print("Saved → mispreds.png")

# Branches
plt.figure(figsize=(6,4))
plt.bar(["Lookups", "Updates", "Cond Branches"],
        [stats["TwoLevelAT.lookups"],
         stats["TwoLevelAT.updates"],
         stats["TwoLevelAT.cond_branches"]])
plt.ylabel("Count")
plt.title("Branch Predictor Activity")
plt.savefig("branches.png")
print("Saved → branches.png")

# IPC
plt.figure(figsize=(6,4))
plt.bar(["IPC"], [ipc])
plt.ylabel("Instructions per Cycle")
plt.title("CPU IPC")
plt.savefig("ipc.png")
print("Saved → ipc.png")

print("\nAll graphs generated successfully!")

