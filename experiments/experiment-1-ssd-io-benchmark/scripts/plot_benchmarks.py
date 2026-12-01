import csv
import os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

folder = os.environ["SCRATCH"] + "/results"

with open(folder + "/repeatability_summary.csv") as f:
    rows = list(csv.DictReader(f))

def get_value(name, metric):
    for row in rows:
        if row["Test"] == name:
            return float(row[metric])
    raise ValueError(name)

sizes = ["4k", "64k", "1m"]

# 1. Sequential bandwidth
plt.figure()
for operation in ["read", "write"]:
    values = [
        get_value(f"repeat-seq-{operation}-{size}", "Avg_BW_MiB_s")
        for size in sizes
    ]
    plt.plot(sizes, values, marker="o", label=operation.capitalize())

plt.title("Sequential SSD Bandwidth")
plt.xlabel("Block Size")
plt.ylabel("Bandwidth (MiB/s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(folder + "/sequential_bandwidth.png", dpi=300)
plt.close()

# 2. Random bandwidth
sizes_random = ["4k", "64k"]

plt.figure()
for operation in ["randread", "randwrite"]:
    values = [
        get_value(f"repeat-random-{operation}-{size}", "Avg_BW_MiB_s")
        for size in sizes_random
    ]
    plt.plot(
        sizes_random, values,
        marker="o", label=operation.capitalize()
    )

plt.title("Random SSD Bandwidth")
plt.xlabel("Block Size")
plt.ylabel("Bandwidth (MiB/s)")
plt.legend()
plt.grid(True)
plt.tight_layout()
plt.savefig(folder + "/random_bandwidth.png", dpi=300)
plt.close()

# 3. Average latency
names = [row["Test"].replace("repeat-", "") for row in rows]
latencies = [float(row["Avg_Latency_us"]) for row in rows]

plt.figure(figsize=(12, 6))
plt.bar(names, latencies)
plt.title("Average SSD I/O Latency")
plt.xlabel("Benchmark")
plt.ylabel("Latency (microseconds)")
plt.xticks(rotation=60, ha="right")
plt.tight_layout()
plt.savefig(folder + "/average_latency.png", dpi=300)
plt.close()

print("Three benchmark graphs generated successfully.")
