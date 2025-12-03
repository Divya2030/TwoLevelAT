#!/bin/bash

set -e

ROOT="$(dirname "$0")/.."
BIN="$ROOT/spec_bin"
GEM5="$ROOT/../gem5/build/X86/gem5.opt"
CFG="$ROOT/../gem5/configs/example/run_two_level_at.py"

OUTDIR="$ROOT/results"
mkdir -p "$OUTDIR"

echo "🚀 Running all TwoLevelAT benchmarks..."

for exe in $BIN/*; do
    name=$(basename "$exe")
    echo "----------------------------------------"
    echo "▶ Running benchmark: $name"
    echo "----------------------------------------"
    
    mkdir -p "$OUTDIR/$name"
    
    $GEM5 \
        --outdir="$OUTDIR/$name" \
        $CFG --cmd="$exe"
done

echo "🎉 All benchmarks finished."
