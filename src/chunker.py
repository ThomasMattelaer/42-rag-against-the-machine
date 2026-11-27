from .models import Chunk
import re


class Chunker():
    """Class to chunk the file into a multiples elements"""

    def __init__(self, max_chunk_size: int = 2000):
        self.max_chunk_size = max_chunk_size

    def chunk_markdown(self, file_path: str) -> list[Chunk]:
        """Chunk markdown type of file"""
        # lire le fichier
        with open(file_path) as f:
            text = f.read()
            print(text)
            all_titles = (
                [m.start() for m in re.finditer(r"^#{1,6}", text, re.MULTILINE)]
            )
            code_blocks = (
                [m.span() for m in
                 re.finditer(r"^```.*?^```", text, re.MULTILINE | re.DOTALL)]
            )
            titles = [
                h for h in all_titles
                if not any(a <= h < b for a, b in code_blocks)
            ]
            start = 0
            end = 0
            chunks = []
            for x in range(len(titles) + 1):
                b = titles[x]
                if x == 0:
                    continue
                if b - start > self.max_chunk_size:
                    print(x)
                    chunks.append((start, end))
                    start = end
                end = b
            chunks.append((start, end))
            print(chunks)
        return chunks

        # trouver les titres
        # Construire les bornes
        #

