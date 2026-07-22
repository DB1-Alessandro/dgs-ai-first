# Riscos de seguranca no uso local de MCP servers

Base: `spec.md`, `exercicio-2.1/tarefa-02/mcp.json`, `exercicio-2.1/tarefa-02/justificativa.md` e `exercicio-2.1/tarefa-03/evidencia.md`.

## Contexto

No contexto local deste projeto, os MCP servers estao sendo usados para:
- ler/escrever artefatos de projeto (`filesystem-rw` em `src/specs/skills`),
- ler fontes de referencia (`filesystem-docs-ro` e `filesystem-corpus-ro`),
- acessar historico Git (`git`),
- manter memoria persistente (`memory`),
- testar capacidades MCP (`everything`).

Mesmo local, esses acessos impactam confidencialidade, integridade e rastreabilidade do repositorio.

## Riscos e mitigacoes

| Risco | Como aparece neste contexto | Impacto | Mitigacao pratica |
|---|---|---|---|
| `filesystem` com escopo amplo demais (ex.: raiz do repo inteira) | Se o server receber `.` ou pastas sem filtro, o agente pode ler arquivos sensiveis como `.env`, tokens locais, configs de credencial e historicos de shell. | Vazamento de segredo e exposicao de dados internos. | Manter escopos minimos separados (como em `mcp.json`), evitar incluir raiz, e aplicar denylist explicita para arquivos sensiveis (`.env*`, `*.pem`, `*.key`, `id_rsa*`). Complementar com ACL local de leitura apenas para o usuario de execucao. |
| Escrita habilitada sem revisao humana (`filesystem-rw`) | O agente pode alterar `src/specs/skills` e introduzir regressao, codigo inseguro ou mudanca nao intencional sem aprovacao. | Perda de integridade, bugs e risco de supply chain interno. | Exigir fluxo de revisao: branch dedicada + PR/review obrigatorio + execucao de testes/lint antes de merge. Para tarefas de consulta, usar somente servers read-only. |
| `git` server permite operacoes de escrita (commit/add/reset/checkout) | Pelas tools vistas na evidencia (`git_commit`, `git_add`, `git_reset`, `git_checkout`), o agente pode reescrever staging, comitar mudancas ruins ou trocar branch sem perceber. | Historico poluido, perda de trabalho local e rastreabilidade fraca. | Rodar `git` em modo leitura quando possivel (policy de ferramentas permitidas), bloquear tools destrutivas no cliente MCP, e manter backup local/commit manual pelo desenvolvedor. |
| `memory` pode persistir dado sensivel ou errado | Decisoes, termos e fatos podem incluir PII, segredo ou regra incorreta; depois isso e reutilizado automaticamente em novas respostas. | Vazamento persistente e propagacao de erro sem visibilidade. | Definir politica de escrita na memoria: nao gravar segredos/PII, usar namespace por projeto, revisao periodica e procedimento de limpeza/expurgo. Registrar fonte de cada fato (link para doc/ADR). |
| `everything` habilitado fora de laboratorio | Server de demonstracao amplia superficie de ataque e pode expor ferramentas nao necessarias ao fluxo diario. | Aumento de risco operacional sem ganho de negocio direto. | Habilitar `everything` apenas em onboarding/troubleshooting, com perfil separado. Em uso diario, remover do `mcp.json` ativo ou condicionar por ambiente (`dev` vs `daily`). |

## Controles minimos recomendados (checklist)

- [ ] Manter principio de least privilege por server e por pasta.
- [ ] Separar servidores de leitura e escrita (ja aplicado) e revisar escopos a cada mudanca de requisito.
- [ ] Bloquear no cliente MCP tools destrutivas quando o objetivo for apenas consulta.
- [ ] Exigir revisao humana para qualquer alteracao de arquivo ou operacao Git de escrita.
- [ ] Tratar `docs/novatech` e `data/retrieval-corpus` como read-only tambem no nivel de permissao do SO (defesa em profundidade).
- [ ] Registrar auditoria minima: quem executou, qual tool MCP foi chamada e qual arquivo/branch foi afetado.

## Priorizacao rapida

1. **Alta:** controle de escrita em `filesystem-rw` e tools destrutivas do `git`.
2. **Alta:** evitar leitura de segredos por escopo amplo de filesystem.
3. **Media:** governanca da memoria persistente (`memory`).
4. **Media:** restringir `everything` a uso didatico controlado.

