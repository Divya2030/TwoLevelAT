# Two-Level Adaptive Training Branch Predictor (Yeh & Patt, MICRO-24)

This repository contains a full gem5 integration of the **Two-Level Adaptive Training (AT)** branch predictor introduced by:

**Tse-Yu Yeh and Yale N. Patt, “Two-Level Adaptive Training Branch Prediction,” MICRO-24, 1991.**

It includes:

- A full gem5 patch (TwoLevelAT predictor)
- Synthetic SPEC-like workloads
- Scripts to build workloads
- Scripts to run all experiments automatically
- Scripts to parse gem5 stats
- Plotting scripts to generate evaluation graphs

This repository produces accuracy/misprediction graphs similar in spirit to the MICRO-24 paper.



---

# 📁 Directory Structure

TwoLevelAT/
├── gem5_patch/ # gem5 predictor patch
│ ├── src/cpu/pred/TwoLevelAT.hh
│ ├── src/cpu/pred/TwoLevelAT.cc
│ └── src/cpu/pred/TwoLevelAT.py
│
├── workloads/ # C workloads (SPEC-like synthetic)
│ ├── doduc.c
│ ├── eqntott.c
│ ├── espresso.c
│ ├── fpppp.c
│ ├── gcc_like.c
│ ├── li.c
│ ├── matrix300.c
│ └── tomcatv.c
│
├── spec_bin/ # compiled workload binaries
│
├── results/ # per-benchmark gem5 output directories
│
├── scripts/ # automation scripts
│ ├── build_workloads.sh
│ ├── run_all_benchmarks.sh
│ ├── parse_stats.py
│ └── plot_results.py
│
├── results.json # merged statistics
├── accuracy.png # generated plot
├── mispreds.png # generated plot
├── lookups.png # generated plot
└── README.md




---

# ⚙️ 1. Install & Patch gem5

Clone gem5:

```bash
git clone https://github.com/gem5/gem5.git
cd gem5

Apply your TwoLevelAT patch:

cp -r ../TwoLevelAT/gem5_patch/src/cpu/pred/ src/cpu/pred/

Rebuild gem5:

scons build/X86/gem5.opt -j$(nproc)

Now gem5 includes the TwoLevelAT predictor.
🧪 2. Build Synthetic Workloads

From inside TwoLevelAT/scripts:

cd TwoLevelAT/scripts
./build_workloads.sh

This builds:

spec_bin/doduc
spec_bin/eqntott
spec_bin/espresso
...

🚀 3. Run All Benchmarks in gem5

cd TwoLevelAT/scripts
./run_all_benchmarks.sh

Results placed in:

TwoLevelAT/results/<benchmark>/stats.txt

📊 4. Parse gem5 Statistics

cd TwoLevelAT/scripts
python3 parse_stats.py

This creates:

TwoLevelAT/results.json

Example:

{
    "eqntott": {
        "lookups": 1109,
        "mispreds": 426,
        "correct": 1510,
        "accuracy": 77.99
    }
}

📈 5. Generate Accuracy / Misprediction Graphs

python3 plot_results.py

Produces:

accuracy.png
mispreds.png
lookups.png

🧠 Predictor Architecture (Summary)

Two-Level Adaptive Training (AT) uses:
1. History Register Table (HRT)

Holds a k-bit shift register of recent branch outcomes.

We support:

    IHRT – Ideal per-branch histories

    AHRT – Set-associative history table

    HHRT – Hashed history table

2. Pattern Table (PT)

Indexed by the k-bit history → each entry stores a finite-state machine (FSM):

    A2 – 2-level saturating counter

    A3 / A4 – deeper FSMs

    LastTime – 1-bit FSM

Prediction Flow

HRT[PC] → k-bit history → index PT → FSM → predict taken/not-taken
After resolving:
  update PT FSM
  shift new result into HRT

This implementation mirrors the MICRO-24 predictor design exactly.
📜 Example Commands

Run one benchmark manually:

../../gem5/build/X86/gem5.opt \
    --outdir=../results/eqntott \
    ../../gem5/configs/example/run_two_level_at.py \
    --cmd=../spec_bin/eqntott

Check stats:

cat results/eqntott/stats.txt | grep TwoLevelAT

🩺 Troubleshooting
❗ All workloads show identical stats

This means gem5 did not run your workload.
Fix: ensure run_two_level_at.py contains:

board.set_se_binary_workload(
    BinaryResource(local_path=args.cmd, resource_class=None)
)

❗ Graphs missing

Run:

python3 parse_stats.py
python3 plot_results.py

❗ Predictor not used

Check config.ini for:

BP: TwoLevelAT

🏁 Conclusion

This repository provides:

✔ Full Two-Level AT predictor inside gem5
✔ SPEC-like workloads
✔ Complete experiment automation
✔ Result parsing + graphs
