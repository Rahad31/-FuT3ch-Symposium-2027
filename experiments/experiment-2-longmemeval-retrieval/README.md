# Experiment 2 – LongMemEval Retrieval Baseline

## 1. Objective

Evaluate a simple retrieval baseline on the LongMemEval dataset and measure its retrieval effectiveness and execution time.

The experiment supports the research question:

"When does storage start to cost an agent-memory step time, and which retrieval choices change that?"

## 2. Dataset

- Dataset: LongMemEval S Cleaned
- Source: `xiaowu0162/longmemeval-cleaned`
- Total questions: 500
- Total conversation sessions: 23,867
- Total messages: 246,750
- Average sessions per question: 47.73
- Minimum sessions per question: 38
- Maximum sessions per question: 62

The raw dataset is stored locally in the `Dataset` directory and is excluded from Git because of its large file size.

## 3. Retrieval Method

The experiment uses a TF-IDF baseline with cosine similarity.

Process:
1. Load a question and its conversation sessions.
2. Combine each session's message content into a text document.
3. Convert the session documents into TF-IDF vectors.
4. Convert the question into a TF-IDF vector.
5. Calculate cosine similarity between the question and all session documents.
6. Rank sessions by similarity.
7. Retrieve the top five sessions.
8. Compare retrieved session IDs with the relevant session IDs.

Metric: Hit@5.

Hit@5 measures whether at least one relevant session appears among the five retrieved sessions. It is a retrieval metric, not final answer accuracy.

## 4. Retrieval Results

| Metric | Result |
|---|---:|
| Total questions | 500 |
| Successful retrievals | 474 |
| Failed retrievals | 26 |
| Hit@5 | 94.8% |
| Top K | 5 |

Calculation:

Hit@5 = 474 / 500 × 100 = 94.8%

## 5. HPC Execution-Time Repeatability

The baseline retrieval script was executed three times on the HexHPC login host.

| Run | Execution time |
|---|---:|
| 1 | 11.829 seconds |
| 2 | 11.764 seconds |
| 3 | 11.801 seconds |
| Average | 11.798 seconds |

The three runs produced the same retrieval result: 474 successful retrievals out of 500 questions.

The observed coefficient of variation was approximately 0.23%.

**Important:** These preliminary timings were measured on the HexHPC login host (`hexhpc.th-deg.de`), not on the `ant20` compute node. The timer includes dataset loading and retrieval computation but excludes writing the result CSV and JSON files. These measurements should not be treated as dedicated compute-node or storage-device benchmarks.

## 6. HPC Environment

- Host: HexHPC login host (`hexhpc.th-deg.de`)
- CPU: Intel Core i7-12700 (12th Gen)
- Reported RAM: 62 GiB
- Operating system kernel: Linux 6.12.0-264.21.1.el10_3.x86_64
- Python: 3.12.16
- Retrieval libraries: NumPy, scikit-learn, SciPy

## 7. Files

### Scripts

- `scripts/baseline_retrieval.py` – runs TF-IDF retrieval and evaluates Hit@5.
- `scripts/dataset_statistics.py` – calculates dataset statistics.
- `scripts/inspect_dataset.py` – inspects dataset structure.
- `scripts/prepare_dataset.py` – prepares the dataset for experiments.

### Results

- `results/baseline_retrieval_results.csv` – Windows baseline per-question results.
- `results/baseline_retrieval_summary.json` – Windows baseline summary.
- `results/baseline_retrieval_results_hpc.csv` – HexHPC per-question results.
- `results/baseline_retrieval_summary_hpc.json` – HexHPC summary.
- `results/retrieval_repeatability.csv` – three-run timing results.

## 8. Limitations and Next Steps

- TF-IDF is a simple lexical retrieval baseline.
- Hit@5 does not measure final answer correctness.
- The initial HPC timing was measured on a login host.
- The current experiment does not yet compare retrieval methods or quantify storage I/O during retrieval.

Next steps:
1. Compare TF-IDF with BM25 retrieval.
2. Investigate hybrid retrieval methods.
3. Measure retrieval latency under different memory sizes.
4. Compare local NVMe and network storage.
5. Study the effect of concurrent agents and active working sets.

## 9. Conclusion

The TF-IDF baseline retrieved at least one relevant session in 474 of 500 questions, achieving a Hit@5 of 94.8%. Three preliminary HexHPC login-host runs showed an average execution time of 11.798 seconds, with low variation. These results establish a baseline for further investigation of retrieval efficiency and storage-related costs in agent memory systems.