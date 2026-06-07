# Historico do chat - exercicio 1.3

- Data da exportacao: 2026-06-06
- Escopo: resumo cronologico do historico visivel desta conversa para o exercicio `1.3`.
- Observacao: este arquivo registra pedidos, acoes e resultados; nao inclui raciocinio interno nem detalhes ocultos.

---

## T01 - Solicitacao da PoC RAG (open-source)

### Pedido do usuario
- Criar uma PoC funcional de RAG com Python, ChromaDB, sentence-transformers e (opcional) LangChain.
- Entregar na pasta `exercicio-1.3` os documentos:
  - `ingestao.md`
  - `busca.md`
  - `prompt-montagem.md`
- Deixar testavel com modelo local via Ollama.

### Acoes executadas
- Criacao dos arquivos de documentacao solicitados.
- Criacao de scripts Python em `exercicio-1.3/pipeline-rag`:
  - `rag_ingest.py`
  - `rag_search.py`
  - `rag_prompt.py`
  - `demo_ollama.py`
  - `requirements.txt`
- Ajustes de robustez (mensagens de erro amigaveis para dependencia ausente e Ollama offline).
- Validacoes estaticas e smoke tests de import/sintaxe.

### Resultado
- Pipeline minimo de ingestao, busca e montagem de prompt entregue.
- Fluxo com Ollama local documentado.

### Pendencias
- Execucao completa depende de ambiente com dependencias instaladas e modelo local disponivel.

---

## T02 - Solicitacao de README

### Pedido do usuario
- "sim, quero o readme.md"

### Acoes executadas
- Criado `exercicio-1.3/pipeline-rag/README.md` com:
  - arquitetura e fluxo;
  - comandos de instalacao e execucao;
  - validacao com perguntas;
  - troubleshooting e proximos passos.
- Ajuste de comando em `prompt-montagem.md` para usar `--llm-model` no demo.

### Resultado
- README completo disponivel para uso operacional da PoC.

---

## T03 - Solicitacao de criterios de aceite

### Pedido do usuario
- "quero o criterios de aceite"
- Confirmacao posterior: "sim quero"

### Acoes executadas
- Inclusao da secao `Criterios de aceite (PoC)` em `exercicio-1.3/pipeline-rag/README.md`.
- Criterios incluidos para:
  - ingestao;
  - retrieval top-k;
  - conflito de versao;
  - casos sem cobertura;
  - grounding/citacao.

### Resultado
- Checklist de aprovacao da PoC registrado no README.

---

## T04 - Pedido para rodar testes sem alterar arquivos

### Pedido do usuario
- Rodar pipeline para testar perguntas, sem criar/alterar arquivos.

### Acoes executadas
- Validacao de ambiente (Python, Ollama, dependencias) por terminal.
- Tentativas de instalacao e execucao em diferentes contextos de ambiente.
- Uso de persistencia temporaria para banco vetorial quando aplicavel.
- Execucao de consultas de teste e retorno de resultados.

### Resultado
- Testes de retrieval e E2E executados em parte.
- Foi reportada divergencia de scripts presentes no workspace em certo momento e solicitada orientacao do usuario para continuar.

---

## T05 - Perguntas de negocio no chat

### Pedido do usuario
- Perguntas diretas:
  - "Qual o prazo de devolucao?"
  - "Posso devolver carga perigosa?"

### Respostas registradas
- Prazo de devolucao: ate 7 dias uteis (processo padrao), com citacao de `POL-001`.
- Carga perigosa: nao elegivel no processo padrao; encaminhar para Gestao de Riscos, com base em `POL-001`.

---

## T06 - Geracao de relatorio de testes

### Pedido do usuario
- "com os dados do arquivo log-terminal-v1 criar um arquivo resultado-testes-v1.md"

### Acoes executadas
- Criado `exercicio-1.3/resultado-testes-v1.md` com:
  - contexto de execucao;
  - resultados por pergunta (top-1/top-2, score);
  - analise de qualidade do retrieval;
  - principais problemas e proximos passos.

### Resultado
- Relatorio consolidado dos testes v1 entregue.

---

## T07 - Pedido atual

### Pedido do usuario
- "extrair esse historico de chat para o arquivo interacoes.md na pasta exercicio-1.3"

### Resultado
- Este arquivo `exercicio-1.3/interacoes.md` foi criado com o historico resumido.

---

## Referencias principais citadas

- `exercicio-1.3/ingestao.md`
- `exercicio-1.3/busca.md`
- `exercicio-1.3/prompt-montagem.md`
- `exercicio-1.3/pipeline-rag/rag_ingest.py`
- `exercicio-1.3/pipeline-rag/rag_search.py`
- `exercicio-1.3/pipeline-rag/rag_prompt.py`
- `exercicio-1.3/pipeline-rag/demo_ollama.py`
- `exercicio-1.3/pipeline-rag/README.md`
- `exercicio-1.3/log-terminal-v1.txt`
- `exercicio-1.3/resultado-testes-v1.md`

---

Se necessario, este historico pode ser expandido para transcricao integral turno a turno.

