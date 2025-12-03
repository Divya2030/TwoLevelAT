#!/bin/bash

set -e

WORKDIR="$(dirname "$0")"
ROOT="$WORKDIR/.."
SRC="$ROOT/workloads"
OUT="$ROOT/spec_bin"

mkdir -p "$OUT"

echo "🏗  Building workloads..."

for file in $SRC/*.c; do
    name=$(basename "$file" .c)
    echo "  → compiling $name"
    gcc -O2 "$file" -o "$OUT/$name"
done

echo "✅ Done. Binaries in spec_bin/"
