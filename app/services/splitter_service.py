from typing import List


class SplitterService:

    def split(self, text: str, chunk_size: int = 600, chunk_overlap: int = 100) -> List[str]:
        if not text:
            return []

        chunks = []
        start = 0
        text_len = len(text)

        while start < text_len:
            end = start + chunk_size
            chunk = text[start:end]

            # 尝试在句子边界处切断
            if end < text_len:
                last_period = chunk.rfind(".")
                last_newline = chunk.rfind("\n")
                cut_point = max(last_period, last_newline)
                if cut_point > chunk_size // 2:
                    chunk = chunk[:cut_point + 1]
                    end = start + cut_point + 1

            chunks.append(chunk.strip())
            start = end - chunk_overlap

        return chunks
