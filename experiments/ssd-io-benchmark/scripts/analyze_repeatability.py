import json
import glob
import os
import csv
import statistics

folder = os.environ["SCRATCH"] + "/results"

groups = {}

for filename in sorted(glob.glob(folder + "/repeat-*.json")):
    with open(filename) as f:
        data = json.load(f)

    job = data["jobs"][0]

    if job["error"] != 0:
        print("ERROR:", filename)
        continue

    for operation in ["read", "write"]:
        result = job[operation]

        if result["io_bytes"] > 0:
            test = os.path.basename(filename)
            test = test.rsplit("-run", 1)[0]

            if test not in groups:
                groups[test] = []

            groups[test].append({
                "bandwidth": result["bw_bytes"] / (1024 * 1024),
                "iops": result["iops"],
                "latency": result["clat_ns"]["mean"] / 1000
            })

output = folder + "/repeatability_summary.csv"

with open(output, "w", newline="") as f:
    writer = csv.writer(f)

    writer.writerow([
        "Test", "Runs",
        "Avg_BW_MiB_s", "SD_BW", "CV_BW_percent",
        "Avg_IOPS", "SD_IOPS", "CV_IOPS_percent",
        "Avg_Latency_us", "SD_Latency", "CV_Latency_percent"
    ])

    print("\nREPEATABILITY ANALYSIS")
    print("=" * 105)

    for test, values in sorted(groups.items()):
        row = [test, len(values)]

        metrics = ["bandwidth", "iops", "latency"]

        for metric in metrics:
            numbers = [v[metric] for v in values]
            avg = statistics.mean(numbers)
            sd = statistics.stdev(numbers) if len(numbers) > 1 else 0
            cv = (sd / avg * 100) if avg else 0

            row.extend([round(avg, 2), round(sd, 2), round(cv, 2)])

        writer.writerow(row)

        print(
            f"{test:<32} "
            f"BW={row[2]:>9.2f} MiB/s "
            f"IOPS={row[5]:>10.2f} "
            f"Latency={row[8]:>8.2f} us "
            f"CV(BW)={row[4]:>6.2f}%"
        )

    print("=" * 105)

print("\nSaved:", output)
