from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional

DEFAULT_COLLECTION_NAME = "novatech_rag"
DEFAULT_EMBED_MODEL = "all-MiniLM-L6-v2"


def _normalize(text: str) -> str:
    return text.lower().strip()


def _is_dangerous_return_query(query: str) -> bool:
    q = _normalize(query)
    has_return_intent = any(token in q for token in ["devol", "devolver", "devolucao"])
    has_dangerous_intent = any(token in q for token in ["perigos", "antt"])
    return has_return_intent and has_dangerous_intent


def _rerank_for_business_rules(query: str, items: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
    if not items:
        return items

    if not _is_dangerous_return_query(query):
        return items

    boosted: List[Dict[str, Any]] = []
    for item in items:
        metadata = item.get("metadata") or {}
        documento = str(metadata.get("documento", ""))
        secao = _normalize(str(metadata.get("secao", "")))
        tipo_fonte = _normalize(str(metadata.get("tipo_fonte", "")))

        bonus = 0.0
        if documento == "POL-001":
            bonus += 0.20
        if "3.2" in secao or "exce" in secao:
            bonus += 0.35
        if tipo_fonte == "faq":
            bonus -= 0.15

        adjusted = dict(item)
        adjusted["_adjusted_score"] = float(item.get("score", 0.0)) + bonus
        boosted.append(adjusted)

    boosted.sort(key=lambda x: (x.get("_adjusted_score", 0.0), x.get("score", 0.0)), reverse=True)
    for item in boosted:
        item.pop("_adjusted_score", None)
    return boosted


def _extract_weight_kg(query: str) -> Optional[float]:
    match = re.search(r"(\d+(?:[\.,]\d+)?)\s*kg", query, flags=re.IGNORECASE)
    if not match:
        return None
    return float(match.group(1).replace(",", "."))


def _coverage_warning(query: str, items: List[Dict[str, Any]]) -> Optional[str]:
    q = _normalize(query)
    weight = _extract_weight_kg(query)
    if "frete" not in q or weight is None or weight >= 500:
        return None

    # PROC-042 cobre frete especial acima de 500kg; abaixo disso, nao ha cobertura na base atual.
    return (
        "ALERTA DE COBERTURA: pergunta de frete abaixo de 500kg detectada. "
        "A base atual nao traz regra formal para esse caso; nao gerar valor de frete e escalar para validacao."
    )


def _inject_pol_32_for_dangerous_return(
    query: str,
    collection: Any,
    query_embedding: List[float],
    items: List[Dict[str, Any]],
    top_k: int,
) -> List[Dict[str, Any]]:
    if not _is_dangerous_return_query(query):
        return items

    has_pol_32 = any(
        str((item.get("metadata") or {}).get("documento", "")) == "POL-001"
        and ("3.2" in _normalize(str((item.get("metadata") or {}).get("secao", ""))
        ) or "exce" in _normalize(str((item.get("metadata") or {}).get("secao", ""))))
        for item in items
    )
    if has_pol_32:
        return items

    pol_result = collection.query(
        query_embeddings=[query_embedding],
        n_results=max(top_k, 8),
        where={"documento": "POL-001"},
        include=["documents", "metadatas", "distances"],
    )
    pol_docs = pol_result.get("documents", [[]])[0]
    pol_metas = pol_result.get("metadatas", [[]])[0]
    pol_distances = pol_result.get("distances", [[]])[0]

    candidate: Optional[Dict[str, Any]] = None
    for document, metadata, distance in zip(pol_docs, pol_metas, pol_distances):
        secao = _normalize(str((metadata or {}).get("secao", "")))
        if "3.2" in secao or "exce" in secao:
            candidate = {
                "text": document,
                "metadata": metadata,
                "distance": float(distance),
                "score": 1 - float(distance),
            }
            break

    if not candidate:
        return items

    candidate_key = (
        str((candidate.get("metadata") or {}).get("documento", "")),
        str((candidate.get("metadata") or {}).get("secao", "")),
        candidate.get("text", ""),
    )
    filtered = []
    for item in items:
        key = (
            str((item.get("metadata") or {}).get("documento", "")),
            str((item.get("metadata") or {}).get("secao", "")),
            item.get("text", ""),
        )
        if key != candidate_key:
            filtered.append(item)

    return [candidate] + filtered[: max(0, top_k - 1)]


def get_collection(persist_dir: Path, collection_name: str):
    try:
        import chromadb
    except ImportError as exc:
        raise SystemExit(
            "Dependencia ausente: chromadb. Instale com `pip install -r requirements.txt` antes de consultar o vector store."
        ) from exc

    client = chromadb.PersistentClient(path=str(persist_dir))
    return client.get_or_create_collection(name=collection_name, metadata={"hnsw:space": "cosine"})


def load_embedding_model(model_name: str):
    try:
        from sentence_transformers import SentenceTransformer
    except ImportError as exc:
        raise SystemExit(
            "Dependencia ausente: sentence-transformers. Instale com `pip install -r requirements.txt` antes de consultar o vector store."
        ) from exc

    return SentenceTransformer(model_name)


def search_chunks(
    query: str,
    persist_dir: Path,
    collection_name: str = DEFAULT_COLLECTION_NAME,
    model_name: str = DEFAULT_EMBED_MODEL,
    top_k: int = 5,
    where: Optional[Dict[str, Any]] = None,
) -> List[Dict[str, Any]]:
    collection = get_collection(persist_dir, collection_name)
    model = load_embedding_model(model_name)
    query_embedding = model.encode([query], normalize_embeddings=True, convert_to_numpy=True)[0].tolist()

    result = collection.query(
        query_embeddings=[query_embedding],
        n_results=top_k,
        where=where,
        include=["documents", "metadatas", "distances"],
    )

    documents = result.get("documents", [[]])[0]
    metadatas = result.get("metadatas", [[]])[0]
    distances = result.get("distances", [[]])[0]

    items: List[Dict[str, Any]] = []
    for document, metadata, distance in zip(documents, metadatas, distances):
        similarity = 1 - float(distance)
        items.append(
            {
                "text": document,
                "metadata": metadata,
                "distance": float(distance),
                "score": similarity,
            }
        )

    items = _inject_pol_32_for_dangerous_return(query, collection, query_embedding, items, top_k)
    return _rerank_for_business_rules(query, items)


def build_where(documento: Optional[str], versao: Optional[str], tipo_fonte: Optional[str]) -> Optional[Dict[str, Any]]:
    clauses: List[Dict[str, Any]] = []
    if documento:
        clauses.append({"documento": documento})
    if versao:
        clauses.append({"versao": versao})
    if tipo_fonte:
        clauses.append({"tipo_fonte": tipo_fonte})

    if not clauses:
        return None
    if len(clauses) == 1:
        return clauses[0]
    return {"$and": clauses}


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Busca vetorial no RAG NovaTech")
    parser.add_argument("--query", required=True, help="Pergunta do atendente")
    parser.add_argument("--persist", type=Path, default=Path(__file__).resolve().parent / "chroma_db", help="Pasta do ChromaDB local")
    parser.add_argument("--collection", default=DEFAULT_COLLECTION_NAME, help="Nome da collection")
    parser.add_argument("--model", default=DEFAULT_EMBED_MODEL, help="Modelo de embeddings")
    parser.add_argument("--top-k", type=int, default=5, help="Quantidade de chunks retornados")
    parser.add_argument("--documento", default=None, help="Filtro opcional por documento")
    parser.add_argument("--versao", default=None, help="Filtro opcional por versao")
    parser.add_argument("--tipo-fonte", default=None, help="Filtro opcional por tipo de fonte")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    where = build_where(args.documento, args.versao, args.tipo_fonte)
    results = search_chunks(
        query=args.query,
        persist_dir=args.persist,
        collection_name=args.collection,
        model_name=args.model,
        top_k=args.top_k,
        where=where,
    )

    print(f"Pergunta: {args.query}")
    print(f"Top-k: {args.top_k}")
    print("-" * 80)
    for index, item in enumerate(results, start=1):
        metadata = item["metadata"]
        print(f"[{index}] score={item['score']:.4f} distance={item['distance']:.4f}")
        print(f"    documento: {metadata.get('documento')} | versao: {metadata.get('versao')} | secao: {metadata.get('secao')}")
        print(f"    arquivo: {metadata.get('arquivo_origem')} | tipo: {metadata.get('tipo_fonte')}")
        print(f"    texto: {item['text']}")
        print()

    warning = _coverage_warning(args.query, results)
    if warning:
        print(warning)


if __name__ == "__main__":
    main()

