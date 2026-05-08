from pypdf import PdfReader


class ParserService:
    SUPPORTED_TYPES = ["txt", "md", "pdf"]

    def parse(self, file_path: str) -> str:
        ext = self._get_ext(file_path)
        if ext not in self.SUPPORTED_TYPES:
            raise ValueError(f"unsupported file type: {ext}")

        if ext == "txt":
            return self._parse_txt(file_path)
        elif ext == "md":
            return self._parse_md(file_path)
        elif ext == "pdf":
            return self._parse_pdf(file_path)

    def _get_ext(self, file_path: str) -> str:
        return file_path.split(".")[-1].lower()

    def _parse_txt(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def _parse_md(self, file_path: str) -> str:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    def _parse_pdf(self, file_path: str) -> str:
        reader = PdfReader(file_path)
        texts = []
        for page in reader.pages:
            text = page.extract_text() or ""
            texts.append(text)
        return "\n".join(texts)
