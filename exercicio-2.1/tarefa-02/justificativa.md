# Justificativa de Least Privilege para `exercicio-2.1/tarefa-02/mcp.json`

Baseado em `spec.md` e nos anexos de contexto, o objetivo e atender todas as necessidades de acesso MCP com o menor escopo possivel.

Arquivo de referencia desta justificativa: `exercicio-2.1/tarefa-02/mcp.json`.

## Estrategia aplicada

- Separacao por responsabilidade: em vez de um unico `filesystem` amplo, foram definidos tres servers (`filesystem-rw`, `filesystem-docs-ro`, `filesystem-corpus-ro`).
- Escopo minimo por pasta: cada server recebe apenas os diretorios estritamente necessarios para sua necessidade.
- Protecao de fontes de referencia: `docs/novatech/` e `data/retrieval-corpus/` foram configurados como leitura (`--read-only`).
- Ferramentas complementares fora do filesystem: historico/branches via `git`; memoria de decisoes e linguagem ubiqua via `memory`.

## Justificativa por server/escopo

### 1) `filesystem-rw`
- **Escopo:** `./src`, `./specs`, `./skills`
- **Por que e o minimo suficiente:** o `spec.md` pede leitura/escrita de codigo, specs e skills. Nao ha necessidade explicita de escrita em outras pastas para cumprir o requisito.
- **Risco evitado:** impede alteracoes acidentais em dados de referencia (`docs/novatech`, `data/retrieval-corpus`) e em outras areas do repo.

### 2) `filesystem-docs-ro`
- **Escopo:** `./docs/novatech`
- **Modo:** `--read-only`
- **Por que e o minimo suficiente:** a documentacao de negocio precisa apenas ser lida para fundamentar respostas/requisitos; nao deve ser editada pelo fluxo de desenvolvimento.
- **Risco evitado:** evita contaminacao da fonte de verdade de negocio por escrita indevida.

### 3) `filesystem-corpus-ro`
- **Escopo:** `./data/retrieval-corpus`
- **Modo:** `--read-only`
- **Por que e o minimo suficiente:** o corpus de chunks e usado para recuperacao/simulacao e validacao; o requisito e somente leitura.
- **Risco evitado:** previne mudanca indevida de chunks, mantendo reprodutibilidade de testes e avaliacoes.

### 4) `git`
- **Escopo:** repositorio local `.`
- **Por que e o minimo suficiente:** cobre a necessidade de historico, diffs e branches sem depender de remoto/GitHub.
- **Risco evitado:** nao amplia acesso a arquivos fora do repositorio.

### 5) `memory`
- **Escopo:** memoria local do projeto (decisoes e linguagem ubiqua)
- **Por que e o minimo suficiente:** atende persistencia sem criar acesso adicional ao filesystem.
- **Risco evitado:** separa conhecimento persistente de edicao de arquivos, reduzindo impacto de erros operacionais.

### 6) `everything`
- **Escopo:** laboratorio MCP (sem path de negocio)
- **Por que foi mantido:** util para onboarding e teste de compatibilidade MCP (`tools/resources/prompts`) conforme necessidade didatica do exercicio.
- **Observacao de seguranca:** nao deve substituir servers de trabalho; uso controlado para aprendizado/diagnostico.

## Sobre o read-only

A configuracao usa `--read-only` nos dois servers de fonte de referencia. Se a versao do server em uso tiver variacao de parametro, manter o mesmo principio com mecanismo equivalente (ex.: opcao oficial de read-only da versao instalada ou permissao de SO/ACL no diretorio).

## Resultado

Com essa composicao, todas as necessidades listadas no `spec.md` sao atendidas com privilegio minimo e separacao clara entre:
- artefatos editaveis do projeto (`src/specs/skills`),
- fontes de referencia imutaveis (`docs/novatech`, `data/retrieval-corpus`),
- historico de versao (`git`),
- memoria persistente (`memory`).


