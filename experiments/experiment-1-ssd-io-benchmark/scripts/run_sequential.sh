#!/bin/bash

set -euo pipefail

RESULTS="$SCRATCH/results"

for BS in 4k 64k 1m
do
    for RW in write read
    do
        echo "================================="
        echo "Sequential $RW - Block size $BS"
        echo "================================="

        "$FIO" \
          --name="sequential-${RW}-${BS}" \
          --filename="$SCRATCH/sequential-test.dat" \
          --size=1G \
          --rw="$RW" \
          --bs="$BS" \
          --ioengine=posixaio \
          --direct=1 \
          --iodepth=1 \
          --runtime=30 \
          --time_based \
          --group_reporting \
          --output-format=json \
          --output="$RESULTS/sequential-${RW}-${BS}.json"
    done
done

rm -f "$SCRATCH/sequential-test.dat"

echo "All sequential benchmarks completed."
