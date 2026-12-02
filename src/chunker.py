from .models import Chunk
import re


class Chunker():
    """Class to chunk the file into a multiples elements"""

    def __init__(self, max_chunk_size: int = 2000):
        self.max_chunk_size = max_chunk_size

    def chunk_markdown(self, file_path: str) -> list[Chunk]:
        """Chunk markdown type of file"""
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
        chunks = self._split(text, titles, file_path)
        return chunks

    def chunk_python(self, file_path: str) -> list[Chunk]:
        pass

    def _split(self,
               text: str,
               cuts: list[int],
               file_path: str) -> list[Chunk]:
        start = 0
        end = 0
        chunks = []
        bornes = cuts + [len(text)]
        for b in bornes:
            if b - start > self.max_chunk_size:
                if end > start:
                    chunk = Chunk(
                        file_path=file_path,
                        first_character_index=start,
                        last_character_index=end,
                        content=text[start:end]
                        )
                    chunks.append(chunk)
                    start = end
            while b - start > self.max_chunk_size:
                new_start = start + self.max_chunk_size
                chunk = Chunk(
                    file_path=file_path,
                    first_character_index=start,
                    last_character_index=new_start,
                    content=text[start:end]
                    )
                chunks.append(chunk)
                start = start + self.max_chunk_size
            end = b
        chunk = Chunk(
            file_path=file_path,
            first_character_index=start,
            last_character_index=end,
            content=text[start:end]
            )
        chunks.append(chunk)
        return chunks
