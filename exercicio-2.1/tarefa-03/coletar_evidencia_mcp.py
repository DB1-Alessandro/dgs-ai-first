import asyncio
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from mcp.client.session import ClientSession
from mcp.client.stdio import StdioServerParameters, stdio_client

ROOT = Path(r"C:\Users\alessandro.brito_ext\OneDrive - Descarbonize Soluções\Área de Trabalho\IA First\DGS\codigo\dgs-ai-first")
NODE_NPX = ROOT / ".tools" / "node-v24.18.0-win-x64" / "npx.cmd"
NODE_HOME = ROOT / ".tools" / "node-v24.18.0-win-x64"
DOCS_DIR = ROOT / "docs" / "novatech"
CORPUS_DIR = ROOT / "data" / "retrieval-corpus"


def obj_to_dict(obj: Any) -> Any:
    if hasattr(obj, "model_dump"):
        return obj.model_dump()
    if isinstance(obj, list):
        return [obj_to_dict(x) for x in obj]
    if isinstance(obj, dict):
        return {k: obj_to_dict(v) for k, v in obj.items()}
    return obj


def extract_text(result: Any) -> str:
    parts = []
    for item in getattr(result, "content", []) or []:
        text = getattr(item, "text", None)
        if text:
            parts.append(text)
    return "\n".join(parts)


def server_env(command: str) -> dict[str, str] | None:
    if command.lower().endswith("npx.cmd"):
        env = os.environ.copy()
        env["PATH"] = f"{NODE_HOME};{env.get('PATH', '')}"
        env["CURL_CA_BUNDLE"] = ""
        return env
    return None


async def with_server(command: str, args: list[str], cwd: Path) -> tuple[Any, list[Any]]:
    params = StdioServerParameters(command=command, args=args, cwd=str(cwd), env=server_env(command))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            init_result = await session.initialize()
            tools_result = await session.list_tools()
            return init_result, tools_result.tools


async def call_tool(command: str, args: list[str], cwd: Path, tool_name: str, tool_args: dict[str, Any]) -> Any:
    params = StdioServerParameters(command=command, args=args, cwd=str(cwd), env=server_env(command))
    async with stdio_client(params) as (read_stream, write_stream):
        async with ClientSession(read_stream, write_stream) as session:
            await session.initialize()
            return await session.call_tool(tool_name, tool_args)


async def main() -> None:
    timestamp = datetime.now(timezone.utc).isoformat()

    evidence: dict[str, Any] = {
        "timestamp_utc": timestamp,
        "root": str(ROOT),
        "servers": {},
        "checks": {},
    }

    fs_docs_args = [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "--read-only",
        str(DOCS_DIR),
    ]
    fs_corpus_args = [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "--read-only",
        str(CORPUS_DIR),
    ]
    git_args = [
        "--repository",
        str(ROOT),
    ]

    fs_docs_init, fs_docs_tools = await with_server(str(NODE_NPX), fs_docs_args, ROOT)
    fs_corpus_init, fs_corpus_tools = await with_server(str(NODE_NPX), fs_corpus_args, ROOT)
    git_init, git_tools = await with_server("mcp-server-git", git_args, ROOT)

    evidence["servers"]["filesystem-docs-ro"] = {
        "command": str(NODE_NPX),
        "args": fs_docs_args,
        "initialize": obj_to_dict(fs_docs_init),
        "tools": [obj_to_dict(t) for t in fs_docs_tools],
    }
    evidence["servers"]["filesystem-corpus-ro"] = {
        "command": str(NODE_NPX),
        "args": fs_corpus_args,
        "initialize": obj_to_dict(fs_corpus_init),
        "tools": [obj_to_dict(t) for t in fs_corpus_tools],
    }
    evidence["servers"]["git"] = {
        "command": "mcp-server-git",
        "args": git_args,
        "initialize": obj_to_dict(git_init),
        "tools": [obj_to_dict(t) for t in git_tools],
    }

    # (a) List and read docs/novatech using filesystem server
    docs_list_result = await call_tool(
        str(NODE_NPX),
        fs_docs_args,
        ROOT,
        "list_directory",
        {"path": str(DOCS_DIR)},
    )
    docs_list_text = extract_text(docs_list_result)

    first_doc = None
    for line in docs_list_text.splitlines():
        line = line.strip()
        if line.startswith("[FILE] "):
            line = line.replace("[FILE] ", "", 1)
        if line.endswith(".md") and not line.endswith("README.md"):
            first_doc = line
            break
    if not first_doc:
        first_doc = "POL-001-politica-devolucao.md"

    doc_path = DOCS_DIR / first_doc
    docs_read_result = await call_tool(
        str(NODE_NPX),
        fs_docs_args,
        ROOT,
        "read_file",
        {"path": str(doc_path)},
    )
    docs_read_text = extract_text(docs_read_result)

    evidence["checks"]["a_docs_list_and_read"] = {
        "list_request": {"tool": "list_directory", "args": {"path": str(DOCS_DIR)}},
        "list_response_excerpt": "\n".join(docs_list_text.splitlines()[:20]),
        "read_request": {"tool": "read_file", "args": {"path": str(doc_path)}},
        "read_response_excerpt": "\n".join(docs_read_text.splitlines()[:20]),
        "selected_document": str(doc_path),
    }

    # (b) Retrieve relevant chunk from retrieval corpus for domain question
    question = "Frete para 600kg para Manaus?"
    corpus_file = CORPUS_DIR / "chunks-novatech.md"
    corpus_read_result = await call_tool(
        str(NODE_NPX),
        fs_corpus_args,
        ROOT,
        "read_file",
        {"path": str(corpus_file)},
    )
    corpus_text = extract_text(corpus_read_result)

    gabarito_match = re.search(
        r'\|\s*"Frete para 600kg para Manaus\?"\s*\|\s*([^|]+?)\s*\|',
        corpus_text,
    )
    gabarito_chunks = gabarito_match.group(1).strip() if gabarito_match else "NA"

    chunk_patterns = [
        ("PROC-042v2-A", r"\*\*Chunk PROC-042v2-A\*\*[^\n]*\n>\s*(.+)"),
        ("PROC-042v2-B", r"\*\*Chunk PROC-042v2-B\*\*[^\n]*\n>\s*(.+)"),
    ]
    recovered = {}
    for name, pattern in chunk_patterns:
        m = re.search(pattern, corpus_text)
        if m:
            recovered[name] = m.group(1).strip()

    evidence["checks"]["b_chunk_retrieval"] = {
        "question": question,
        "gabarito_chunks_from_map": gabarito_chunks,
        "read_request": {"tool": "read_file", "args": {"path": str(corpus_file)}},
        "recovered_chunks": recovered,
    }

    # (c) Read git history via git server
    git_tool_names = [t.name for t in git_tools]
    history_tool = "git_log" if "git_log" in git_tool_names else ("log" if "log" in git_tool_names else None)

    git_history_result = None
    history_error = None
    if history_tool:
        try:
            git_history_result = await call_tool(
                "mcp-server-git",
                git_args,
                ROOT,
                history_tool,
                {"repo_path": str(ROOT), "max_count": 5},
            )
        except Exception:
            try:
                git_history_result = await call_tool(
                    "mcp-server-git",
                    git_args,
                    ROOT,
                    history_tool,
                    {"repo_path": str(ROOT), "max_count": 5},
                )
            except Exception as ex:
                history_error = str(ex)
    else:
        history_error = "No log-like tool name found in git tools"

    git_history_text = extract_text(git_history_result) if git_history_result else ""
    evidence["checks"]["c_git_history"] = {
        "available_git_tools": git_tool_names,
        "selected_history_tool": history_tool,
        "history_response_excerpt": "\n".join(git_history_text.splitlines()[:30]),
        "error": history_error,
    }

    out_path = ROOT / "exercicio-2.1" / "tarefa-03" / "evidence-raw.json"
    out_path.write_text(json.dumps(evidence, indent=2, ensure_ascii=False), encoding="utf-8")
    print(str(out_path))


if __name__ == "__main__":
    asyncio.run(main())




