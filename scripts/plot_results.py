import json
import matplotlib.pyplot as plt
import os

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
DATA = os.path.join(ROOT, "results.json")

if not os.path.isfile(DATA):
    raise FileNotFoundError(f"results.json not found at: {DATA}")

with open(DATA) as f:
    stats = json.load(f)

benches = list(stats.keys())
acc = [stats[b]["accuracy"] for b in benches]
misp = [stats[b]["mispreds"] for b in benches]
look = [stats[b]["lookups"] for b in benches]

# ---------------- Accuracy ----------------
plt.figure(figsize=(10,5))
plt.bar(benches, acc)
plt.ylabel("Accuracy (%)")
plt.title("TwoLevelAT Prediction Accuracy")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(ROOT, "accuracy.png"))

# ---------------- Mispredictions ----------------
plt.figure(figsize=(10,5))
plt.bar(benches, misp, color="red")
plt.ylabel("Mispredictions")
plt.title("TwoLevelAT Mispredictions")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(ROOT, "mispreds.png"))

# ---------------- Lookups ----------------
plt.figure(figsize=(10,5))
plt.bar(benches, look, color="orange")
plt.ylabel("Lookups")
plt.title("TwoLevelAT Lookups")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig(os.path.join(ROOT, "lookups.png"))

print("Generated: accuracy.png, mispreds.png, lookups.png")

