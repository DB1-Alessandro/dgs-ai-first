from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path
from typing import Dict, Iterable, List, Tuple

DEFAULT_COLLECTION_NAME = "novatech_rag"
DEFAULT_EMBED_MODEL = "all-MiniLM-L6-v2"
DEFAULT_TARGET_WORDS = 300
DEFAULT_OVERLAP_WORDS = 30


def normalize_text(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def extract_doc_id(file_path: Path) -> str:
    stem = file_path.stem
    match = re.match(r"([A-Z]+-\d+(?:-v\d+)?)", stem)
    return match.group(1) if match else stem


def extract_version(text: str) -> str:
    patterns = [
        r"(?im)^\*\*Versão:\*\*\s*(.+)$",
        r"(?im)^Versão:\s*(.+)$",
        r"(?im)^\*\*Version:\*\*\s*(.+)$",
    ]
    for pattern in patterns:
        match = re.search(pattern, text)
        if match:
            return match.group(1).strip()
    return "desconhecida"


def extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return fallback


def split_sections(text: str) -> List[Tuple[str, str]]:
    lines = text.splitlines()
    sections: List[Tuple[str, List[str]]] = []
    current_heading = ""
    current_body: List[str] = []

    for line in lines:
        if re.match(r"^#{1,6}\s+", line):
            if current_heading or current_body:
                sections.append((current_heading, current_body))
            current_heading = line.strip()
            current_body = []
        else:
            current_body.append(line)

    if current_heading or current_body:
        sections.append((current_heading, current_body))

    normalized: List[Tuple[str, str]] = []
    for heading, body_lines in sections:
        body = normalize_text("\n".join(body_lines))
        if heading:
            normalized.append((heading, body))
        elif body:
            normalized.append(("", body))
    return normalized


def word_count(text: str) -> int:
    return len(text.split())


def split_long_paragraph(paragraph: str, max_words: int, overlap_words: int) -> List[str]:
    words = paragraph.split()
    if len(words) <= max_words:
        return [paragraph.strip()]

    parts: List[str] = []
    start = 0
    step = max(1, max_words - overlap_words)
    while start < len(words):
        end = min(start + max_words, len(words))
        parts.append(" ".join(words[start:end]).strip())
        if end >= len(words):
            break
        start += step
    return parts


def chunk_section(section_heading: str, section_body: str, target_words: int = DEFAULT_TARGET_WORDS, overlap_words: int = DEFAULT_OVERLAP_WORDS) -> List[str]:
    body = normalize_text(section_body)
    if not body:
        return []

    paragraphs = [p.strip() for p in re.split(r"\n\s*\n", body) if p.strip()]
    if not paragraphs:
        return []

    max_words_without_overlap = max(1, target_words - overlap_words)
    chunks: List[str] = []
    current_parts: List[str] = []
    current_words = 0

    def flush_current() -> None:
        nonlocal current_parts, current_words
        if not current_parts:
            return
        chunk_text = "\n\n".join(current_parts).strip()
        if chunk_text:
            chunks.append(chunk_text)
        current_parts = []
        current_words = 0

    for paragraph in paragraphs:
        for segment in split_long_paragraph(paragraph, max_words_without_overlap, overlap_words):
            segment_words = word_count(segment)
            if not current_parts:
                current_parts = [segment]
                current_words = segment_words
                continue

            prospective = current_words + segment_words
            if prospective <= target_words:
                current_parts.append(segment)
                current_words = prospective
                continue

            previous_chunk = "\n\n".join(current_parts).strip()
            flush_current()

            if overlap_words and previous_chunk:
                overlap_text = " ".join(previous_chunk.split()[-overlap_words:])
                current_parts = [overlap_text] if overlap_text else []
                current_words = word_count(overlap_text)
            else:
                current_parts = []
                current_words = 0

            if not current_parts:
                current_parts = [segment]
                current_words = segment_words
            else:
                current_parts.append(segment)
                current_words += segment_words

    flush_current()
    return chunks


def build_chunks(file_path: Path) -> List[Dict[str, str]]:
    raw_text = file_path.read_text(encoding="utf-8")
    text = normalize_text(raw_text)
    doc_id = extract_doc_id(file_path)
    version = extract_version(text)
    title = extract_title(text, file_path.stem)
    sections = split_sections(text)
    if not sections:
        sections = [("", text)]

    chunks: List[Dict[str, str]] = []
    chunk_index = 0
    for section_index, (heading, body) in enumerate(sections, start=1):
        section_label = heading or title
        section_chunks = chunk_section(section_label, body)
        for local_index, chunk_text in enumerate(section_chunks, start=1):
            chunks.append(
                {
                    "id": sha1_id(file_path, section_index, local_index, chunk_text),
                    "text": chunk_text,
                    "metadata": {
                        "documento": doc_id,
                        "titulo": title,
                        "versao": version,
                        "secao": section_label,
                        "arquivo_origem": file_path.name,
                        "chunk_index": chunk_index,
                        "tipo_fonte": infer_source_type(file_path.name),
                    },
                }
            )
            chunk_index += 1
    return chunks


def infer_source_type(file_name: str) -> str:
    upper_name = file_name.upper()
    if "FAQ" in upper_name:
        return "faq"
    if "SLA" in upper_name:
        return "sla"
    if "POL" in upper_name or "PROC" in upper_name:
        return "normativo"
    return "documento"


def sha1_id(file_path: Path, section_index: int, chunk_index: int, chunk_text: str) -> str:
    payload = f"{file_path.name}:{section_index}:{chunk_index}:{chunk_text}".encode("utf-8")
    return hashlib.sha1(payload).hexdigest()


def load_embedding_model(model_name: str):
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise SystemExit(
            "Dependencia ausente: sentence-transformers. Instale com `pip install -r requirements.txt` antes de ingerir os documentos."
        ) from exc

    return SentenceTransformer(model_name)


def get_collection(persist_dir: Path, collection_name: str):
    try:
        import chromadb
    except ImportError as exc:
        raise SystemExit(
            "Dependencia ausente: chromadb. Instale com `pip install -r requirements.txt` antes de ingerir os documentos."
        ) from exc

    client = chromadb.PersistentClient(path=str(persist_dir))
    return client.get_or_create_collection(name=collection_name, metadata={"hnsw:space": "cosine"})


def ingest_documents(source_dir: Path, persist_dir: Path, collection_name: str, model_name: str, reset: bool = False) -> Dict[str, int]:
    persist_dir.mkdir(parents=True, exist_ok=True)
    try:
        import chromadb
    except ImportError as exc:
        raise SystemExit(
            "Dependencia ausente: chromadb. Instale com `pip install -r requirements.txt` antes de ingerir os documentos."
        ) from exc

    client = chromadb.PersistentClient(path=str(persist_dir))
    if reset:
        try:
            client.delete_collection(collection_name)
        except Exception:
            pass
    collection = client.get_or_create_collection(name=collection_name, metadata={"hnsw:space": "cosine"})
    model = load_embedding_model(model_name)

    files = sorted(source_dir.glob("*.md"))
    all_chunks: List[Dict[str, str]] = []
    for file_path in files:
        if file_path.name.lower().startswith("readme"):
            continue
        all_chunks.extend(build_chunks(file_path))

    if not all_chunks:
        return {"documents": 0, "chunks": 0}

    ids = [chunk["id"] for chunk in all_chunks]
    texts = [chunk["text"] for chunk in all_chunks]
    metadatas = [chunk["metadata"] for chunk in all_chunks]
    embeddings = model.encode(texts, normalize_embeddings=True, batch_size=32, convert_to_numpy=True).tolist()
    collection.upsert(ids=ids, documents=texts, metadatas=metadatas, embeddings=embeddings)
    return {"documents": len(files), "chunks": len(all_chunks)}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Ingestao do RAG NovaTech com ChromaDB local")
    parser.add_argument("--source", type=Path, default=Path(__file__).resolve().parent / "documentacao", help="Pasta com os documentos Markdown")
    parser.add_argument("--persist", type=Path, default=Path(__file__).resolve().parent / "chroma_db", help="Pasta do banco local do ChromaDB")
    parser.add_argument("--collection", default=DEFAULT_COLLECTION_NAME, help="Nome da collection")
    parser.add_argument("--model", default=DEFAULT_EMBED_MODEL, help="Modelo de embeddings do sentence-transformers")
    parser.add_argument("--reset", action="store_true", help="Apaga a collection antes de ingerir")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    stats = ingest_documents(args.source, args.persist, args.collection, args.model, args.reset)
    print(f"Documentos processados: {stats['documents']}")
    print(f"Chunks ingeridos: {stats['chunks']}")
    print(f"ChromaDB persistido em: {args.persist}")


if __name__ == "__main__":
    main()

