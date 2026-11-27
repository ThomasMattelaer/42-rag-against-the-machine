from fire import Fire
from .errors import RagError
from .chunker import Chunker
import sys


class RagCLI:
    """Point d'entrée CLI du système RAG."""

    def index(self, max_chunk_size: int = 2000) -> None:
        """Ingest data/raw/ and build the index under data/processed/."""
        print(max_chunk_size)
        chunker = Chunker(max_chunk_size)
        chunks = chunker.chunk_markdown("data/raw/vllm-0.10.1/docs/features/lora.md")



    def search(self, query: str, k: int = 10) -> None:
        """Return the top-k sources for a single query."""
        if k <= 0:
            raise RagError("K needs to be positif")
        if not query:
            raise RagError("Empty Query")

    def search_dataset(self,
                       dataset_path: str,
                       save_directory: str,
                       k: int = 10) -> None:
        """Run search over a whole dataset and write a JSON file."""
        if k <= 0:
            raise RagError("K needs to be positf")
        if not dataset_path or not save_directory:
            raise RagError("Invalid Path")

    def answer(self, query: str, k: int = 10) -> None:
        """Answer a single query using the retrieved context."""
        if k <= 0:
            raise RagError("K needs to be positif")
        if not query:
            raise RagError("Empty Query")

    def answer_dataset(self,
                       student_search_results_path: str,
                       save_directory: str) -> None:
        """Generate answers for a dataset, producing a JSON file"""
        if not student_search_results_path or not save_directory:
            raise RagError("Invalid path")

    def evaluate(self,
                 student_search_results_path: str,
                 dataset_path: str) -> None:
        """Report your own recall@k against a ground-truth dataset,
        for your own testing."""
        if not student_search_results_path or not dataset_path:
            raise RagError("Invalid path")


if __name__ == "__main__":
    try:
        Fire(RagCLI)
    except (RagError) as e:
        print(f"[Error from Rag commands] : {e}", file=sys.stderr)
        sys.exit(1)
    except KeyboardInterrupt:
        print("Programm interrupted", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"[Error] Bug: {e}", file=sys.stderr)
        sys.exit(1)
