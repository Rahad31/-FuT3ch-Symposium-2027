import json
from pathlib import Path
from statistics import mean

DATASET_PATH = Path(__file__).parent.parent / "longmemeval_s_cleaned.json"

with open(DATASET_PATH, "r", encoding="utf-8") as file:
    data = json.load(file)

session_counts = [
    len(item["haystack_sessions"]) for item in data
]

message_counts = [
    sum(len(session) for session in item["haystack_sessions"])
    for item in data
]

print("LONGMEMEVAL DATASET STATISTICS")
print("=" * 40)

print("Total questions:", len(data))
print("Total sessions:", sum(session_counts))
print("Average sessions per question:", round(mean(session_counts), 2))
print("Minimum sessions:", min(session_counts))
print("Maximum sessions:", max(session_counts))

print("\nConversation statistics:")
print("Total messages:", sum(message_counts))
print("Average messages per question:", round(mean(message_counts), 2))
print("Minimum messages:", min(message_counts))
print("Maximum messages:", max(message_counts))