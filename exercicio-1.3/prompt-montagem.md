# Montagem de Prompt - PoC RAG NovaTech

Este documento descreve a etapa final da PoC: juntar system prompt, chunks recuperados e pergunta do usuario em um prompt completo pronto para o LLM local via Ollama.

## Objetivo

A funcao de montagem deve transformar o resultado do retrieval em um prompt unico, claro e auditavel.

## Estrutura do prompt

A proposta minima e:

1. **System prompt**: regras de seguranca, estilo, prioridade de fontes e fallback.
2. **Contexto recuperado**: lista de chunks com documento, versao, secao e score.
3. **Pergunta do usuario**: consulta original do atendente.
4. **Instrucoes finais**: responder apenas com base no contexto, citar fontes e sinalizar lacuna se houver.

## Arquivo de referencia

O script sugerido e `pipeline-rag/rag_prompt.py`.

Ele pode expor uma funcao como:

```python
def build_prompt(question, chunks, system_prompt=None):
    ...
```

## Boas praticas para a montagem

- Colocar os chunks mais relevantes primeiro.
- Repetir documento, versao e secao em cada bloco.
- Manter o prompt curto o suficiente para caber no modelo local.
- Nao injetar chunks sem metadados.

## Teste com Ollama local

A PoC deve ser testavel com um modelo local rodando em `Ollama`.

Antes de executar o demo, garanta que o servico esteja ativo:

```powershell
ollama serve
ollama pull llama3.1
```

### Exemplo de fluxo

```powershell
cd ".\pipeline-rag"
python .\demo_ollama.py --query "Qual o SLA do cliente Gold?" --top-k 5 --llm-model llama3.1
```

### O que o demo faz

1. busca os chunks mais proximos;
2. monta o prompt completo;
3. envia o prompt para a API local do Ollama (`http://localhost:11434`);
4. imprime a resposta do modelo.

## Observacao sobre o system prompt

A versao de producao pode reutilizar o `system-prompt-novatech.md` existente no exercicio 1.2. Para a PoC, basta carregar esse conteudo ou usar um fallback curto embutido no script.

## Arquivo de referencia

- `pipeline-rag/rag_prompt.py`
- `pipeline-rag/demo_ollama.py`




