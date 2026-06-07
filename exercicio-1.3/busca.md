# Busca - PoC RAG NovaTech

Este documento descreve a etapa de busca do prototipo: receber uma pergunta, gerar embedding, consultar o `ChromaDB` e retornar os chunks mais similares com score.

## Objetivo

Implementar uma funcao de retrieval simples e testavel que:

1. recebe uma pergunta em linguagem natural;
2. gera o embedding da pergunta com o mesmo modelo usado na ingestao;
3. consulta o vector store local;
4. retorna os `N` chunks mais proximos, junto com metadados e score de similaridade.

## Script de busca

O script principal sugerido e `pipeline-rag/rag_search.py`.

### O que a funcao deve devolver

Cada resultado deve conter:

- `texto` do chunk;
- `documento` e `versao`;
- `secao` de origem;
- `distance` retornada pelo ChromaDB;
- `score` convertido para uma heuristica de similaridade.

## Conversao de score

Como o ChromaDB retorna distancia, a PoC pode transformar isso em um score simples para facilitar leitura:

- `score ~= 1 - distance` quando o espacamento for cosine.

Isso nao e uma probabilidade; e apenas uma forma pratica de ordenar e exibir resultados.

## Busca por metadados

A funcao de busca aceita filtro opcional por metadados. Isso e importante para casos como:

- buscar somente `PROC-042-v2`;
- restringir a `SLA-2024`;
- evitar mistura de FAQ com documento normativo quando a pergunta for critica.

## Fluxo da funcao

1. gerar embedding da pergunta;
2. chamar `collection.query(...)` no ChromaDB;
3. receber os top-k chunks;
4. organizar o resultado em uma lista com texto, metadados e score;
5. devolver essa lista para a etapa de montagem de prompt.

## Exemplo de uso

```powershell
cd ".\pipeline-rag"
python .\rag_search.py --query "Qual o prazo de devolucao?" --top-k 5
```

## Casos de teste recomendados

Use as perguntas do Anexo B para validar se o retrieval esta coerente:

- `Qual o prazo de devolucao?`
- `Posso devolver carga perigosa?`
- `Qual o SLA do cliente Gold?`
- `Frete para 600kg para Manaus?`
- `O que acontece com carga danificada?`

## Arquivo de referencia

- `pipeline-rag/rag_search.py`


