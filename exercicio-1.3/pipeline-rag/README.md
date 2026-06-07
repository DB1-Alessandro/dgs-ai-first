# PoC RAG NovaTech (Local, Open-Source)

Prototipo funcional de RAG para validar viabilidade tecnica antes de investimento em licencas Azure.

## O que este PoC cobre

- ingestao de documentos Markdown;
- chunking semantico por secao;
- embeddings com `sentence-transformers` (`all-MiniLM-L6-v2`);
- armazenamento vetorial local com `ChromaDB`;
- retrieval top-k com score de similaridade;
- montagem de prompt com contexto recuperado;
- resposta local com `Ollama`.

## Arquitetura (fluxo)

```text
Documentos (.md)
   -> rag_ingest.py
      -> chunking + metadados
      -> embeddings (MiniLM)
      -> ChromaDB local

Pergunta do atendente
   -> rag_search.py
      -> embedding da pergunta
      -> top-k chunks similares

Chunks + pergunta + system prompt
   -> rag_prompt.py
      -> prompt final

Prompt final
   -> demo_ollama.py
      -> Ollama local
      -> resposta com base documental
```

## Estrutura da pasta

```text
pipeline-rag/
  documentacao/
    FAQ-atendimento.md
    POL-001-politica-devolucao.md
    PROC-042-frete-especial-v1.md
    PROC-042-v2-frete-especial-revisado.md
    SLA-2024-tabela-sla-clientes.md
  rag_ingest.py
  rag_search.py
  rag_prompt.py
  demo_ollama.py
  requirements.txt
  README.md
```

## Pre-requisitos

- Python 3.10+
- Ollama instalado localmente
- modelo local (exemplo): `llama3.1`

## Instalacao

Execute a partir de `exercicio-1.3/pipeline-rag`:

```powershell
pip install -r requirements.txt
```

## Etapa 1 - Ingestao

Gera chunks, embeddings e persiste no ChromaDB local.

```powershell
python .\rag_ingest.py --source .\documentacao --persist .\chroma_db --reset
```

Saida esperada (exemplo):

```text
Documentos processados: 5
Chunks ingeridos: <N>
ChromaDB persistido em: .\chroma_db
```

## Etapa 2 - Busca vetorial

Recupera os top-k chunks mais similares com score e metadados.

```powershell
python .\rag_search.py --query "Qual o prazo de devolucao?" --top-k 5
```

Exemplo com filtro por documento:

```powershell
python .\rag_search.py --query "Qual o multiplicador para o Sudeste?" --top-k 5 --documento PROC-042-v2
```

## Etapa 3 - Montagem de prompt

Modulo `rag_prompt.py` monta:

- system prompt;
- contexto recuperado (chunks + metadados + score);
- pergunta;
- instrucoes finais anti-alucinacao.

O `demo_ollama.py` usa esse modulo automaticamente.

## Etapa 4 - Teste ponta a ponta com Ollama

Suba o servico e baixe o modelo local:

```powershell
ollama serve
ollama pull llama3.1
```

Em outro terminal, rode o demo:

```powershell
python .\demo_ollama.py --query "Qual o SLA do cliente Gold?" --top-k 5 --llm-model llama3.1
```

Opcional: inspecionar o prompt final enviado ao LLM.

```powershell
python .\demo_ollama.py --query "Posso devolver carga perigosa?" --top-k 5 --llm-model llama3.1 --show-prompt
```

## Perguntas de validacao recomendadas

Use casos alinhados ao Anexo B:

- `Qual o prazo de devolucao?`
- `Posso devolver carga perigosa?`
- `Qual o SLA do cliente Gold?`
- `Frete para 600kg para Manaus?`
- `Frete para 300kg para Salvador?` (esperado: lacuna de cobertura)
- `O que acontece com carga danificada?` (esperado: cobertura principal no FAQ)

## Criterios de aceite (PoC)

Considere a PoC aprovada quando todos os itens abaixo passarem.

### 1) Ingestao

- Executar:

```powershell
python .\rag_ingest.py --source .\documentacao --persist .\chroma_db --reset
```

- Criterios:
  - comando finaliza sem erro;
  - imprime `Documentos processados: 5`;
  - imprime `Chunks ingeridos:` com valor maior que `0`.

### 2) Retrieval minimo (top-k)

- Executar (exemplos):

```powershell
python .\rag_search.py --query "Qual o prazo de devolucao?" --top-k 5
python .\rag_search.py --query "Posso devolver carga perigosa?" --top-k 5
python .\rag_search.py --query "Qual o SLA do cliente Gold?" --top-k 5
```

- Criterios:
  - para cada pergunta, ao menos 1 resultado no top-3 deve vir do documento esperado:
    - devolucao: `POL-001`;
    - carga perigosa (devolucao): `POL-001`;
    - SLA Gold: `SLA-2024`.

### 3) Conflito de versao (frete especial)

- Executar:

```powershell
python .\rag_search.py --query "Qual o multiplicador para o Sudeste?" --top-k 5 --documento PROC-042-v2
```

- Criterios:
  - resultados retornam apenas chunks de `PROC-042-v2`;
  - nao aparece chunk de `PROC-042` v1 com filtro aplicado.

### 4) Sem cobertura documental

- Executar:

```powershell
python .\demo_ollama.py --query "Frete para 300kg para Salvador?" --top-k 5 --llm-model llama3.1
```

- Criterios:
  - resposta nao inventa valor de frete;
  - resposta explicita falta de cobertura suficiente para `<500kg` e sugere escalonamento/validacao.

### 5) Grounding e citacao

- Executar:

```powershell
python .\demo_ollama.py --query "Qual o SLA do cliente Gold?" --top-k 5 --llm-model llama3.1
```

- Criterios:
  - resposta menciona base documental (documento/secao/versao ou equivalente);
  - prazos informados batem com `SLA-2024` (2h primeira resposta e 24h resolucao para chamados gerais).

## Decisoes tecnicas do chunking

- estrategia: section-aware + word window;
- tamanho alvo: ~300 palavras por chunk;
- overlap: ~30 palavras;
- metadados por chunk: `documento`, `versao`, `secao`, `arquivo_origem`, `chunk_index`, `tipo_fonte`.

Racional: preservar contexto normativo e reduzir mistura entre `PROC-042` v1 e v2.

## Troubleshooting

- `Dependencia ausente: chromadb...`
  - rode `pip install -r requirements.txt`.
- `Dependencia ausente: sentence-transformers...`
  - rode `pip install -r requirements.txt`.
- `Nao foi possivel acessar o Ollama local...`
  - confirme se `ollama serve` esta ativo em `http://localhost:11434`.
- Busca sem resultados relevantes
  - confirme se a ingestao foi executada com `--reset` e se os arquivos estao em `documentacao/`.

## Limites desta PoC

- sem controle de ACL por usuario;
- sem reranker dedicado;
- sem avaliacao automatica de qualidade (precision@k, groundedness);
- parser simples para Markdown (nao trata layout avancado de PDF/OCR).

## Proximos passos naturais

1. adicionar reranking (cross-encoder) para reduzir contradicoes;
2. incluir filtros obrigatorios por versao/data para perguntas de frete;
3. criar suite de avaliacao com perguntas gabaritadas do Anexo B;
4. adicionar telemetria de latencia e taxa de resposta sem cobertura.


