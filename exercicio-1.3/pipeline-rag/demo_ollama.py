from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any, Dict
from urllib import error, request

from rag_prompt import build_prompt, load_system_prompt
from rag_search import search_chunks

DEFAULT_OLLAMA_URL = "http://localhost:11434/api/generate"
DEFAULT_MODEL = "llama3.1"
DEFAULT_COLLECTION_NAME = "novatech_rag"
DEFAULT_EMBED_MODEL = "all-MiniLM-L6-v2"


def call_ollama(prompt: str, model: str, url: str = DEFAULT_OLLAMA_URL) -> str:
    payload = {
        "model": model,
        "prompt": prompt,
        "stream": False,
        "options": {
            "temperature": 0.1,
        },
    }
    data = json.dumps(payload).encode("utf-8")
    req = request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with request.urlopen(req, timeout=120) as response:
            result = json.loads(response.read().decode("utf-8"))
    except error.URLError as exc:
        raise SystemExit(
            "Nao foi possivel acessar o Ollama local. Verifique se o servico esta em execucao em http://localhost:11434."
        ) from exc
    return result.get("response", "")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Demo end-to-end do RAG NovaTech com Ollama local")
    parser.add_argument("--query", required=True, help="Pergunta do atendente")
    parser.add_argument("--persist", type=Path, default=Path(__file__).resolve().parent / "chroma_db", help="Pasta do ChromaDB local")
    parser.add_argument("--collection", default=DEFAULT_COLLECTION_NAME, help="Nome da collection")
    parser.add_argument("--model", default=DEFAULT_EMBED_MODEL, help="Modelo de embeddings")
    parser.add_argument("--llm-model", default=DEFAULT_MODEL, help="Modelo local do Ollama")
    parser.add_argument("--top-k", type=int, default=5, help="Quantidade de chunks recuperados")
    parser.add_argument("--system-prompt-file", type=Path, default=Path(__file__).resolve().parents[2] / "exercicio-1.2" / "system-prompt-novatech.md", help="Arquivo do system prompt base")
    parser.add_argument("--ollama-url", default=DEFAULT_OLLAMA_URL, help="Endpoint da API do Ollama")
    parser.add_argument("--show-prompt", action="store_true", help="Imprime o prompt final antes de chamar o modelo")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    results = search_chunks(
        query=args.query,
        persist_dir=args.persist,
        collection_name=args.collection,
        model_name=args.model,
        top_k=args.top_k,
    )
    system_prompt = load_system_prompt(args.system_prompt_file if args.system_prompt_file.exists() else None)
    prompt = build_prompt(args.query, results, system_prompt=system_prompt)

    if args.show_prompt:
        print("PROMPT FINAL\n" + "=" * 80)
        print(prompt)
        print("=" * 80)

    answer = call_ollama(prompt=prompt, model=args.llm_model, url=args.ollama_url)
    print(answer)


if __name__ == "__main__":
    main()


