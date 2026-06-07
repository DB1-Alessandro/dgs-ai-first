# Resultado dos Testes v1 - Pipeline RAG

## Contexto

- Fonte de evidencias: `exercicio-1.3/log-terminal-v1.txt`.
- Script executado: `python .\\rag_search.py`.
- Parametro usado: `--top-k 2` em todas as consultas.
- Observacao recorrente no terminal: aviso de requisicao sem autenticacao ao HF Hub.

## Execucoes realizadas

1. `Qual o prazo de devolucao?`
2. `Posso devolver carga perigosa?`
3. `Qual o SLA do cliente Gold?`
4. `Qual o SLA do cliente Platinum?`
5. `Frete para 600kg para Manaus?`

## Resultados por pergunta

| Pergunta | Top-1 | Score | Top-2 | Score | Leitura rapida |
|---|---|---:|---|---:|---|
| Qual o prazo de devolucao? | `POL-001` secao `3.5 Custos de devolucao` | 0.5648 | `POL-001` secao `3.3 Procedimento` | 0.5305 | Parcialmente adequado (nao trouxe secao 3.1 prazo geral no top-2). |
| Posso devolver carga perigosa? | `PROC-042 v1` secao `4 Condicoes especiais` | 0.5660 | `FAQ` item 22 (seguro de carga) | 0.5449 | Inadequado para o intent (deveria priorizar `POL-001` secao 3.2). |
| Qual o SLA do cliente Gold? | `SLA-2024` secao `5 Medicao e reportes` | 0.5600 | `FAQ` item 27 | 0.5311 | Parcialmente adequado (nao trouxe tabela de SLA no top-2). |
| Qual o SLA do cliente Platinum? | `FAQ` item 15 (nao existe Platinum) | 0.5382 | `SLA-2024` secao `5 Medicao` | 0.5030 | Parcialmente adequado (acertou inexistencia no FAQ, faltou secao de tiers como principal). |
| Frete para 600kg para Manaus? | `PROC-042 v1` secao `1 Objetivo` | 0.5444 | `PROC-042-v2` secao `1 Objetivo` | 0.5001 | Inadequado para calculo (nao trouxe formula/multiplicadores). |

## Analise de qualidade do retrieval

- O comportamento geral foi **instavel para perguntas criticas de negocio**.
- Para intents simples, houve recuperacao de documento correto, mas com secao subotima.
- Para intents com regra especifica (carga perigosa, frete 600kg/Manaus), o top-2 nao trouxe os chunks mais normativos/operacionais esperados.
- O FAQ apareceu com frequencia alta no top-2, inclusive quando havia base normativa mais forte.

## Principais problemas observados

1. **Baixa precisao de secao**: recupera documento certo, mas trecho menos util para resposta direta.
2. **Competicao FAQ vs normativo**: FAQ subindo para top-2 em perguntas que exigem regra formal.
3. **Conflito de versao em frete**: v1 e v2 aparecem sem desambiguacao temporal/versao.
4. **Perda de chunks chave**: para frete 600kg/Manaus nao entraram formula e multiplicadores no top-2.

## Conclusao objetiva

O teste v1 mostrou que a busca sem filtros e sem reranking ainda nao atende com confiabilidade os casos mais sensiveis. O pipeline recupera conteudo relacionado, mas nem sempre o trecho correto para resposta operacional auditavel.

## Proximos passos recomendados (v2)

1. Aplicar **filtros por metadados** (`documento`, `versao`, `tipo_fonte`) por tipo de pergunta.
2. Inserir **reranking** para priorizar trechos normativos com numeros/regras.
3. Reduzir peso de FAQ em perguntas criticas (prazo, valor, politica).
4. Aumentar `top-k` para 5-8 e validar se os chunks esperados entram antes da montagem do prompt.
5. Criar suite de validacao com perguntas gabaritadas (Anexo B) e metas minimas de hit no top-3.

