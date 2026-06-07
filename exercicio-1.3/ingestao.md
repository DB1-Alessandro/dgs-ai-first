# Ingestao - PoC RAG NovaTech

Este documento descreve a etapa de ingestao do prototipo funcional de RAG usando ferramentas gratuitas/open-source.

## Objetivo

Ler os documentos do Anexo A em `pipeline-rag/documentacao/`, dividir o conteudo em chunks com metadados, gerar embeddings com `sentence-transformers` e persistir tudo localmente no `ChromaDB`.

## Stack usada

- Python
- ChromaDB local
- `sentence-transformers` com o modelo `all-MiniLM-L6-v2`
- Orquestracao manual em Python
- Ollama apenas na etapa de teste de resposta final

## Estrategia de chunking

Para esta PoC, a estrategia recomendada e **section-aware + word window**:

1. cada documento Markdown e dividido por blocos de heading (`#`, `##`, `###`);
2. cada bloco vira a unidade semantica base;
3. quando um bloco e longo demais, ele e quebrado em janelas de palavras com sobreposicao pequena.

### Justificativa

- Preserva a estrutura documental original.
- Evita misturar regras de documentos diferentes, importante no caso de `PROC-042 v1` x `PROC-042-v2`.
- Mantem tabelas e listas mais proximas do contexto original.
- Funciona bem para uma PoC sem depender de parseador de layout mais complexo.

### Parametros sugeridos

- tamanho alvo: `~300 palavras por chunk`
- overlap: `~30 palavras`
- top-k na busca: `5` a `8` chunks

Esses valores ficam dentro de uma faixa segura para a janela de contexto e sao pequenos o suficiente para recuperar trechos relevantes sem jogar contexto demais no prompt.

## Metadados armazenados no ChromaDB

Cada chunk deve ser salvo com, no minimo:

- `documento` - nome logico do documento
- `versao` - quando existir
- `secao` - heading de origem
- `arquivo_origem` - arquivo Markdown de entrada
- `chunk_index` - ordem do chunk dentro do documento
- `tipo_fonte` - `normativo`, `faq`, `sla`, etc.

Esses campos ajudam a filtrar conflitos e a montar citacoes depois.

## Script de ingestao

O script principal sugerido e `pipeline-rag/rag_ingest.py`.

### Fluxo executado pelo script

1. ler os arquivos `.md` da pasta `pipeline-rag/documentacao/`;
2. normalizar o texto;
3. extrair titulo, versao e outras informacoes basicas;
4. quebrar o texto em chunks;
5. gerar embeddings com `all-MiniLM-L6-v2`;
6. persistir textos, vetores e metadados em um banco local do ChromaDB.

## Comandos de execucao

```powershell
cd ".\pipeline-rag"
pip install -r requirements.txt
python .\rag_ingest.py --source .\documentacao --persist .\chroma_db --reset
```

## Saida esperada

Ao final da ingestao, o script deve informar:

- quantidade de documentos processados;
- quantidade de chunks gerados;
- caminho do banco local do ChromaDB.

## Observacao importante para a NovaTech

Como ha documentos com versoes conflitantes, a ingestao precisa preservar metadados suficientes para permitir filtragem posterior. Na pratica, isso significa nao misturar `PROC-042` e `PROC-042-v2` no mesmo chunk e manter a origem de cada trecho.

## Arquivo de referencia

- `pipeline-rag/rag_ingest.py`


