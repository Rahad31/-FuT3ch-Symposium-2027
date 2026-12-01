#!/bin/bash

set -euo pipefail

for RUN in 1 2 3
do
    echo "================================="
    echo "REPEATABILITY RUN $RUN"
    echo "================================="

    for BS in 4k 64k 1m
    do
        for RW in read write
        do
            echo "Sequential $RW - $BS"

            "$FIO" \
              --name="seq-${RW}-${BS}-run${RUN}" \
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
              --output="$SCRATCH/results/repeat-seq-${RW}-${BS}-run${RUN}.json"
        done
    done

    for BS in 4k 64k
    do
        for RW in randread randwrite
        do
            echo "Random $RW - $BS"

            "$FIO" \
              --name="random-${RW}-${BS}-run${RUN}" \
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
              --output="$SCRATCH/results/repeat-random-${RW}-${BS}-run${RUN}.json"
        done
    done
done

echo "All repeatability tests completed."
