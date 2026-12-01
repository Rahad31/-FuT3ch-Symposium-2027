#!/bin/bash

set -euo pipefail

for BS in 4k 64k
do
    for RW in randread randwrite
    do
        echo "================================="
        echo "Random $RW - Block size $BS"
        echo "================================="

        "$FIO" \
          --name="random-${RW}-${BS}" \
          --filename="$SCRATCH/random-test.dat" \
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
          --output="$SCRATCH/results/random-${RW}-${BS}.json"
    done
done

echo "All random benchmarks completed."
