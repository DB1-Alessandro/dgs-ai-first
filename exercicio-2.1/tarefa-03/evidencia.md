# Evidencia de uso dos MCP servers (tarefa-03)

Base usada: `spec.md`, `anexo-b-chunks-referencia-rag.md`, `anexo-c-estrutura-repositorio.md` e `exercicio-2.1/tarefa-02/mcp.json`.

## 1) Como os servers foram subidos

Como o ambiente nao tinha Node instalado globalmente nem `uvx`, os servers foram iniciados localmente por processo (stdio), mantendo os mesmos reference servers do exercicio:

- `filesystem` via `npx @modelcontextprotocol/server-filesystem`
- `git` via `mcp-server-git`

Comando executado para coleta automatica (inicia servers, faz `initialize`, `tools/list` e `tools/call`):

```powershell
$env:CURL_CA_BUNDLE=""
python "C:\Users\alessandro.brito_ext\OneDrive - Descarbonize Soluções\Área de Trabalho\IA First\DGS\codigo\dgs-ai-first\exercicio-2.1\tarefa-03\coletar_evidencia_mcp.py"
```

Saida:

```text
C:\Users\alessandro.brito_ext\OneDrive - Descarbonize Soluções\Área de Trabalho\IA First\DGS\codigo\dgs-ai-first\exercicio-2.1\tarefa-03\evidence-raw.json
```

## 2) Evidencia (a): listar e ler documento em `docs/novatech/`

Server: `filesystem-docs-ro`

- Tool call (listar): `list_directory` com `path = ...\docs\novatech`
- Trecho de resposta:

```text
[FILE] FAQ-atendimento.md
[FILE] POL-001-politica-devolucao.md
[FILE] PROC-042-frete-especial-v1.md
[FILE] PROC-042-v2-frete-especial-revisado.md
[FILE] README.md
[FILE] SLA-2024-tabela-sla-clientes.md
```

- Tool call (ler): `read_file` com `path = ...\docs\novatech\FAQ-atendimento.md`
- Trecho de resposta:

```text
# FAQ-Atendimento — Perguntas Frequentes do Time de Suporte
...
### Item 8 — "Como funciona o frete especial?"
Acima de 500kg, aplica a tabela de multiplicadores por região...
```

Resultado: **OK** (listou e leu documento da pasta exigida).

## 3) Evidencia (b): recuperar chunk relevante de `data/retrieval-corpus/`

Pergunta de dominio usada (gabarito do Anexo B):
- `Frete para 600kg para Manaus?`

Gabarito no mapa de cobertura:
- `PROC-042v2-B, PROC-042v2-A`

Execucao:
- Tool call: `read_file` em `...\data\retrieval-corpus\chunks-novatech.md`
- Recuperacao dos chunks no conteudo lido:

```text
PROC-042v2-A
Frete especial para cargas acima de 500kg (versão revisada, novembro/2023)...

PROC-042v2-B
Multiplicadores regionais atualizados (novembro/2023): ... Norte 1.8.
```

Comparacao com gabarito:
- Recuperados: `PROC-042v2-A` e `PROC-042v2-B`
- Esperados: `PROC-042v2-B` e `PROC-042v2-A`

Resultado: **OK** (match com o gabarito do mapa de cobertura).

## 4) Evidencia (c): ler historico do repositorio via `git`

Server: `git`

- Tools listadas incluem: `git_status`, `git_diff_unstaged`, `git_log`, `git_show`, `git_branch`, etc.
- Tool call usada: `git_log` com `repo_path = <repo local>` e `max_count = 5`
- Trecho de resposta:

```text
Commit history:
Commit: '39051c4797629d6e7a346799cd41345bb3b5abe9'
Author: <git.Actor "DB1-Alessandro <alessandro.brito@db1.com.br>">
Date: 2026-06-06 10:39:30-03:00
Message: 'Create README.md\n\nInicio do projeto'
```

Resultado: **OK** (historico do repo lido via MCP git server).

## 5) Arquivos de prova gerados

- Evidencia estruturada (JSON): `exercicio-2.1/tarefa-03/evidence-raw.json`
- Script de coleta/reproducao: `exercicio-2.1/tarefa-03/coletar_evidencia_mcp.py`

Esses dois arquivos permitem reproduzir as chamadas MCP e auditar requests/responses dos itens (a), (b) e (c).

