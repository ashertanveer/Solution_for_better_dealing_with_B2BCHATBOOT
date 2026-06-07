import os
import pickle
from pathlib import Path

import faiss
from dotenv import load_dotenv
from PyPDF2 import PdfReader
from sentence_transformers import SentenceTransformer
import docx

load_dotenv(dotenv_path=Path(__file__).parent / ".env")

CHUNK_SIZE = 512
OVERLAP = 50
TOP_K = 3
MODEL_NAME = "all-MiniLM-L6-v2"

class RAGManager:
    def __init__(self):
        self.embedding_model = SentenceTransformer(MODEL_NAME)
        self.index_path = Path(__file__).parent / "faiss_index.bin"
        self.meta_path = Path(__file__).parent / "faiss_metadata.pkl"
        self.upload_dir = Path(__file__).parent / "uploads"
        self.upload_dir.mkdir(exist_ok=True)
        self.index = None
        self.metadata = []
        self.dimension = self.embedding_model.get_sentence_embedding_dimension()

    def load_state(self):
        if self.index_path.exists() and self.meta_path.exists():
            self.index = faiss.read_index(str(self.index_path))
            with open(self.meta_path, "rb") as file:
                self.metadata = pickle.load(file)
        else:
            self.index = faiss.IndexFlatL2(self.dimension)
            self.metadata = []

    def save_state(self):
        faiss.write_index(self.index, str(self.index_path))
        with open(self.meta_path, "wb") as file:
            pickle.dump(self.metadata, file)

    def add_document(self, file_path: Path):
        text = self._extract_text(file_path)
        chunks = self._chunk_text(text)
        if not chunks:
            return

        embeddings = self.embedding_model.encode(chunks, convert_to_numpy=True)
        self.index.add(embeddings)
        for chunk in chunks:
            self.metadata.append({"text": chunk, "source": file_path.name})

        self.save_state()

    def answer_question(self, question: str) -> str:
        if len(self.metadata) == 0 or self.index.ntotal == 0:
            return "I don't have that information."

        query_embedding = self.embedding_model.encode(question, convert_to_numpy=True)
        distances, indices = self.index.search(query_embedding.reshape(1, -1), TOP_K)
        top_chunks = []
        for index in indices[0]:
            if index < 0 or index >= len(self.metadata):
                continue
            top_chunks.append(self.metadata[index]["text"])

        if not top_chunks:
            return "I don't have that information."

        context = "\n\n---\n\n".join(top_chunks)
        return (
            "I found the following relevant information from uploaded documents:\n\n"
            f"{context}"
        )

    def _extract_text(self, file_path: Path) -> str:
        if file_path.suffix.lower() == ".pdf":
            return self._load_pdf(file_path)
        if file_path.suffix.lower() in {".docx", ".doc"}:
            return self._load_docx(file_path)
        return ""

    def _load_pdf(self, file_path: Path) -> str:
        reader = PdfReader(str(file_path))
        pages = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)

    def _load_docx(self, file_path: Path) -> str:
        document = docx.Document(str(file_path))
        paragraphs = [paragraph.text for paragraph in document.paragraphs]
        return "\n".join(paragraphs)

    def _chunk_text(self, text: str) -> list[str]:
        words = text.replace("\n", " ").split()
        if not words:
            return []

        chunks = []
        start = 0
        while start < len(words):
            end = min(start + CHUNK_SIZE, len(words))
            chunks.append(" ".join(words[start:end]))
            start += CHUNK_SIZE - OVERLAP
        return chunks
