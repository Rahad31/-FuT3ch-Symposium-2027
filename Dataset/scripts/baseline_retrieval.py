
import json
import csv
from pathlib import Path
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

BASE_DIR = Path(__file__).parent.parent
INPUT_FILE = BASE_DIR / "processed" / "longmemeval_basic.json"
OUTPUT_DIR = BASE_DIR / "processed"

CSV_FILE = OUTPUT_DIR / "baseline_retrieval_results.csv"
SUMMARY_FILE = OUTPUT_DIR / "baseline_retrieval_summary.json"

OUTPUT_DIR.mkdir(exist_ok=True)

with open(INPUT_FILE, "r", encoding="utf-8") as file:
    data = json.load(file)


def retrieve_sessions(question, sessions, top_k=5):
    documents = []

    for session in sessions:
        text = " ".join(
            message.get("content", "")
            for message in session
        )
        documents.append(text)

    vectorizer = TfidfVectorizer(stop_words="english")
    session_vectors = vectorizer.fit_transform(documents)
    question_vector = vectorizer.transform([question])

    similarities = cosine_similarity(
        question_vector, session_vectors
    ).flatten()

    ranked_indices = similarities.argsort()[::-1][:top_k]
    return ranked_indices


results = []
successful_retrievals = 0
total_questions = len(data)

print("LONGMEMEVAL BASELINE RETRIEVAL EVALUATION")
print("=" * 50)

for number, sample in enumerate(data, start=1):

    retrieved_indices = retrieve_sessions(
        sample["question"],
        sample["sessions"],
        top_k=5
    )

    retrieved_ids = [
        sample["haystack_session_ids"][int(index)]
        for index in retrieved_indices
    ]

    expected_ids = set(sample["answer_session_ids"])
    hit = bool(set(retrieved_ids) & expected_ids)

    if hit:
        successful_retrievals += 1

    results.append({
        "question_id": sample["question_id"],
        "question_type": sample["question_type"],
        "hit_at_5": int(hit),
        "retrieved_session_ids": ";".join(retrieved_ids),
        "relevant_session_ids": ";".join(sorted(expected_ids))
    })

    if number % 50 == 0:
        print(f"Processed {number}/{total_questions} questions")


hit_rate = successful_retrievals / total_questions

with open(CSV_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=[
            "question_id",
            "question_type",
            "hit_at_5",
            "retrieved_session_ids",
            "relevant_session_ids"
        ]
    )
    writer.writeheader()
    writer.writerows(results)

summary = {
    "method": "TF-IDF baseline",
    "dataset": "LongMemEval S Cleaned",
    "total_questions": total_questions,
    "top_k": 5,
    "successful_retrievals": successful_retrievals,
    "failed_retrievals": total_questions - successful_retrievals,
    "hit_at_5": round(hit_rate, 4),
    "hit_at_5_percentage": round(hit_rate * 100, 2)
}

with open(SUMMARY_FILE, "w", encoding="utf-8") as file:
    json.dump(summary, file, indent=4)

print("\nFINAL RESULTS")
print("=" * 50)
print("Total questions:", total_questions)
print("Successful retrievals:", successful_retrievals)
print("Failed retrievals:", total_questions - successful_retrievals)
print("Hit@5:", round(hit_rate, 4))
print("Hit@5 percentage:", round(hit_rate * 100, 2), "%")
print("\nSaved CSV:", CSV_FILE)
print("Saved summary:", SUMMARY_FILE)
