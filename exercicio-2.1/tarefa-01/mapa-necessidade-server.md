# Mapa de Necessidade -> Reference Server (MCP)

Base: `spec.md`, `cenario.md`, `cenario-2-continuacao.md` e `anexo-c-estrutura-repositorio.md`.

## Premissas
- Todos os servers abaixo sao locais e gratuitos (reference servers MCP).
- O repositorio e trabalhado localmente nesta fase (sem remoto/GitHub).
- O consumidor principal e o assistente de IA usado pelo time DB1 (Tech Lead, Devs, QA e Product Specialist) durante escrita de artefatos e desenvolvimento.

## Mapeamento por necessidade

| Necessidade do projeto | Reference server | O que expoe (tools/resources/prompts) | Quem consome | Pasta/escopo recebido |
|---|---|---|---|---|
| Codigo, specs e skills do repositorio (ler e escrever) | `filesystem` | **Tools:** leitura/escrita/listagem/edicao de arquivos; **Resources:** arvore de arquivos autorizada; **Prompts:** normalmente nao expoe prompts de dominio (foco em I/O de arquivos). | Assistente de IA + time tecnico (Tech Lead e Devs, com apoio de QA/Product Specialist). | `./src`, `./specs`, `./skills`, `./prompts`, `./tests`, `./docs` |
| Documentacao de negocio da NovaTech (somente leitura) | `filesystem` | **Tools:** leitura/listagem de arquivos; **Resources:** documentos de negocio no path permitido; **Prompts:** nao obrigatorio para este caso. | Assistente de IA para fundamentar respostas, gerar requisitos, guardrails e testes. | `./docs/novatech/` |
| Corpus de chunks para recuperacao (somente leitura) | `filesystem` | **Tools:** leitura/listagem de arquivos de corpus; **Resources:** chunks e metadados locais; **Prompts:** nao obrigatorio para este caso. | Assistente de IA + Dev/QA para simular RAG, validar cobertura e criar fixtures de teste. | `./data/retrieval-corpus/` |
| Historico/branches do repositorio | `git` | **Tools:** status, log, diff, branch, show/blame (operacoes Git locais); **Resources:** estado e historico do repositorio; **Prompts:** em geral nao e o foco. | Assistente de IA + Tech Lead/Devs para revisar mudancas, rastrear decisoes e apoiar code review. | Repositorio local `.` |
| Memoria persistente de decisoes e linguagem ubiqua do projeto | `memory` | **Tools:** criar/atualizar/buscar entidades e relacoes; **Resources:** grafo persistente de fatos (termos de dominio, decisoes, regras); **Prompts:** pode apoiar templates de recuperacao de contexto, quando suportado pelo cliente. | Assistente de IA + todo o time (especialmente Tech Lead e Product Specialist para consistencia de linguagem). | Escopo logico do projeto `novatech-assistant` (namespace unico para evitar mistura com outros projetos). |
| Explorar primitivas MCP (tools/resources/prompts) para onboarding e testes de integracao | `everything` | **Tools:** conjunto demonstrativo amplo para exercitar chamadas; **Resources:** exemplos sinteticos do proprio server; **Prompts:** exemplos/templates de uso MCP. | Assistente de IA + time (uso didatico, validacao de cliente MCP e troubleshooting). | Sem pasta de negocio; escopo de laboratorio/local. |

## Visao consolidada por server

- `filesystem`: cobre acesso a codigo/artefatos e a base documental/chunks locais.
- `git`: cobre auditoria de historico, diff e branches do repositorio local.
- `memory`: cobre memoria persistente de linguagem ubiqua e decisoes arquiteturais/produto.
- `everything`: cobre aprendizado e validacao tecnica do protocolo MCP (nao substitui os servers de producao local).

## Escopo minimo recomendado para `.mcp/mcp.json`

```json
{
  "mcpServers": {
    "filesystem": {
      "command": "npx",
      "args": [
        "-y",
        "@modelcontextprotocol/server-filesystem",
        "./src",
        "./specs",
        "./skills",
        "./prompts",
        "./docs",
        "./data",
        "./tests"
      ]
    },
    "git": {
      "command": "uvx",
      "args": ["mcp-server-git", "--repository", "."]
    },
    "memory": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-memory"]
    },
    "everything": {
      "command": "npx",
      "args": ["-y", "@modelcontextprotocol/server-everything"]
    }
  }
}
```

> Observacao: os nomes de pacotes/comandos podem evoluir; validar versoes no repositorio oficial de servers MCP antes de ativar no ambiente.

