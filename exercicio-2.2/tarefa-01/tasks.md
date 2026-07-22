# Tasks — Implementação de spec com SDD (endpoint query)

Base: `plan.md`, `spec.md`, `cenario.md`, `cenario-2-continuacao.md` e `anexo-c-estrutura-repositorio.md`.

## Objetivo
Decompor a implementação inicial do endpoint `query` em tarefas atômicas, verificáveis e alinhadas ao padrão do projeto (TypeScript, Zod, Azure Functions v4).

## Tasks

### SDD-T01 — Consolidar contexto funcional da API
- **Descrição:** Consolidar requisitos mínimos do primeiro incremento do endpoint: entrada obrigatória (`question`), retorno 400 para input inválido e 200 para input válido.
- **Critérios de aceite:**
  - Requisito funcional mínimo documentado.
  - Regra de validação de entrada explicitada.
  - Contrato inicial de sucesso/erro descrito.
- **Dependências:** Nenhuma.
- **Estimativa:** P.

### SDD-T02 — Estruturar scaffold do projeto local da tarefa
- **Descrição:** Criar projeto isolado da tarefa com `package.json`, `tsconfig.json`, `host.json` e `vitest.config.ts`.
- **Critérios de aceite:**
  - Dependências de `@azure/functions` e `zod` presentes.
  - TypeScript em modo `strict`.
  - Scripts `build` e `test` configurados.
- **Dependências:** `SDD-T01`.
- **Estimativa:** M.

### SDD-T03 — Implementar schema Zod de validação
- **Descrição:** Implementar validação de payload com Zod para `question`, `sessionId` e `topK`.
- **Critérios de aceite:**
  - `question` obrigatório e não vazio.
  - `sessionId` opcional e inválido quando vazio/whitespace.
  - `topK` opcional com default e limites 1..10.
- **Dependências:** `SDD-T02`.
- **Estimativa:** P.

### SDD-T04 — Implementar handler Azure Functions v4
- **Descrição:** Criar handler HTTP `POST /api/query` com retorno de erro para JSON inválido e validação de schema.
- **Critérios de aceite:**
  - Erro `invalid_json` com status 400 quando `request.json()` falhar.
  - Erro `validation_error` com status 400 quando schema falhar.
  - Retorno 200 para payload válido com contrato inicial de resposta.
- **Dependências:** `SDD-T03`.
- **Estimativa:** M.

### SDD-T05 — Registrar endpoint no `app.http`
- **Descrição:** Registrar trigger HTTP no padrão Azure Functions v4 com rota `query`, método `POST` e `authLevel` adequado.
- **Critérios de aceite:**
  - Registro em `index.ts` usando `app.http(...)`.
  - Handler correto associado.
  - Configuração coerente com execução local.
- **Dependências:** `SDD-T04`.
- **Estimativa:** P.

### SDD-T06 — Cobrir cenários unitários principais
- **Descrição:** Implementar testes unitários de validador e handler para caminho feliz e erros de validação.
- **Critérios de aceite:**
  - Teste de payload válido com default `topK`.
  - Teste de `question` ausente/vazia.
  - Teste de resposta 200 no handler para input válido.
- **Dependências:** `SDD-T03`, `SDD-T04`.
- **Estimativa:** M.

### SDD-T07 — Expandir testes de erro/limite
- **Descrição:** Adicionar cenários críticos de robustez da API.
- **Critérios de aceite:**
  - Teste de `invalid_json` no handler.
  - Testes de `topK` fora da faixa (0 e 11).
  - Teste de `sessionId` inválido (whitespace).
  - Asserções do contrato completo de erro (`status`, `headers`, `error`, `message`, `details`).
- **Dependências:** `SDD-T06`.
- **Estimativa:** M.

### SDD-T08 — Evidenciar iteração com Copilot e conexão com cenário 1
- **Descrição:** Atualizar evidência com ciclo de iteração (v1 → crítica → v2) e vínculo explícito com ADRs relevantes.
- **Critérios de aceite:**
  - Evidência textual do ciclo de iteração.
  - Menção explícita a ADR-0001, ADR-0002, ADR-0003 e ADR-0004 com impacto no endpoint.
  - Registro dos comandos de validação executados (`build`/`test`).
- **Dependências:** `SDD-T07`.
- **Estimativa:** P.

## Sequência sugerida de execução
1. `SDD-T01`
2. `SDD-T02`
3. `SDD-T03`
4. `SDD-T04`
5. `SDD-T05`
6. `SDD-T06`
7. `SDD-T07`
8. `SDD-T08`

