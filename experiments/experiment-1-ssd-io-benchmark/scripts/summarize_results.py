import json
import glob
import os

folder = os.environ["SCRATCH"] + "/results"

print("\nSSD BENCHMARK SUMMARY")
print("=" * 90)
print(f"{'Test':<30} {'BW (MiB/s)':>12} {'IOPS':>12} {'Latency (us)':>15}")
print("-" * 90)

for filename in sorted(glob.glob(folder + "/*.json")):
    with open(filename) as f:
        data = json.load(f)

    job = data["jobs"][0]

    for operation in ["read", "write"]:
        result = job[operation]

        if result["io_bytes"] > 0:
            bw = result["bw_bytes"] / (1024 * 1024)
            iops = result["iops"]
            latency = result["clat_ns"]["mean"] / 1000

            print(
                f"{os.path.basename(filename):<30} "
                f"{bw:>12.2f} {iops:>12.2f} {latency:>15.2f}"
            )

print("=" * 90)
