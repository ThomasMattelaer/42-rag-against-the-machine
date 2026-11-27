# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project status

42 school project "RAG against the machine". The repo currently contains only the subject (`docs /RAG.md`, converted from `docs /RAG.pdf`; note the trailing space in the folder name). No code exists yet. Everything below comes from the subject's hard requirements, and the automated grader depends on them. Read `docs /RAG.md` before you make design decisions.

## What is being built

A RAG system over the vLLM codebase (`data/raw/vllm-0.10.1/...`). It has four stages:

1. **Index.** Chunk the files and persist the index under `data/processed/`. Python and Markdown/text must use two distinct chunking strategies. Retrieval must implement TF-IDF or BM25 (other methods can be added on top). Indexing the full corpus must take ≤ 5 min.
2. **Retrieve.** Return the top-k sources as `file_path` plus `first_character_index`/`last_character_index`.
3. **Augment and generate.** Generate answers with `Qwen/Qwen3-0.6B`, which is mandatory and the default. Answers must stay grounded in the retrieved chunks.
4. **Evaluate.** Recall@k: a hit means the same file with a character-range IoU ≥ 0.05.

Targets: recall@5 ≥ 80% on docs questions and ≥ 50% on code questions. 200 questions must be retrieved in ≤ 90 s.

## Grader-critical constraints

- `file_path` must match the corpus path verbatim (e.g. `data/raw/vllm-0.10.1/docs/features/lora.md`), relative to the repo root.
- No retrieved source may exceed 2000 characters. A single violation invalidates the whole output. `--max_chunk_size` defaults to 2000.
- Output JSON must conform to the pydantic models in the subject (`MinimalSource`, `MinimalSearchResults`, `MinimalAnswer`, `StudentSearchResults`, `StudentSearchResultsAndAnswer`, `RagDataset`, …). Extra fields are allowed. Use pydantic only for data models; services (indexer, retriever, pipeline) are plain classes.
- Never import or call the `moulinette` binary from the code.
- The CLI must never crash with a traceback. It must handle an empty or nonsensical query, `k=0`, missing files and malformed JSON.
- Never hard-code input or output paths. They are always CLI arguments.

## CLI (Python Fire, entry point `src/__main__.py`)

```
uv run python -m src index --max_chunk_size 2000
uv run python -m src search "<query>" --k 10
uv run python -m src search_dataset --dataset_path <json> --k 10 --save_directory data/output/search_results/<DatasetScope>
uv run python -m src answer "<query>" --k 10
uv run python -m src answer_dataset --student_search_results_path <json> --save_directory data/output/search_results_and_answer/<DatasetScope>
uv run python -m src evaluate --student_search_results_path <json> --dataset_path <json>
```

`<DatasetScope>` is `UnansweredQuestions` or `AnsweredQuestions`. Use tqdm for long-running operations.

Official scoring, run manually outside the code:

```
./moulinette evaluate_student_search_results <student_results.json> data/datasets/AnsweredQuestions/<same>.json --k 10 --max_context_length 2000
```

## Tooling

- Python ≥ 3.10. Manage it with **uv** only, because the grader runs just `uv sync`. Commit `pyproject.toml` and `uv.lock`.
- The Makefile must provide `install`, `run`, `debug` (pdb), `clean`, `lint` and optionally `lint-strict`.
- `make lint` runs `flake8 .` and `mypy . --warn-return-any --warn-unused-ignores --ignore-missing-imports --disallow-untyped-defs --check-untyped-defs`. This also applies to bonus code.
- Every function needs type hints and a PEP 257 docstring (Google or NumPy style).
- Tests use pytest. They are not graded.
- Do not commit `data/` contents, model weights or generated outputs.

## README

The README's required first line, its sections and its English-only rule are in `docs /RAG.md` §VIII.
