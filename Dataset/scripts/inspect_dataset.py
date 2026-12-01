import json
from pathlib import Path
from collections import Counter

DATASET_PATH = Path(__file__).parent.parent / "longmemeval_s_cleaned.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)

print("LONGMEMEVAL DATASET INSPECTION")
print("=" * 40)

print(f"Total questions: {len(data)}")

question_types = Counter(
    item["question_type"] for item in data
)

print("\nQuestion types:")
for question_type, count in question_types.items():
    print(f"{question_type}: {count}")

print("\nFirst record:")
first = data[0]

print("Question ID:", first["question_id"])
print("Question:", first["question"])
print("Answer:", first["answer"])
print("Number of sessions:", len(first["haystack_sessions"]))

print("\nDataset inspection completed.")