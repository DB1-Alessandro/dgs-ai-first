# Resumo Executivo - Viabilidade Tecnica do Assistente NovaTech

## Decisao executiva

- A implementacao do assistente com arquitetura RAG e tecnicamente viavel no ambiente Microsoft/Azure.
- O principal risco nao e capacidade de modelo, e sim qualidade de ingestao e governanca de versoes documentais.
- Recomendacao: seguir com arquitetura RAG em fases, com controle explicito de versao e data para regras de frete (PROC-042 v1 x v2).

## Escala da base e impacto no projeto

- Base estimada: ~`6,27M` tokens (`~4,7M` palavras) considerando SharePoint, wiki e planilhas.
- Ordem de grandeza:
  - PDFs: ~`5,33M` tokens.
  - Wiki: ~`0,80M` tokens.
  - Planilhas: ~`0,13M` tokens.
- Implicacao: custo e latencia sao gerenciaveis com indexacao, mas exigem pipeline robusto de limpeza, enriquecimento e versionamento.

## Orcamento de contexto e estrategia de retrieval

- Janela GPT-4o: `128K` tokens; com `~2K` de instrucoes, sobram `~126K` tokens.
- Capacidade teorica: `252` chunks de `~500` tokens; porem isso nao e operacionalmente recomendavel.
- Faixa pratica por pergunta: `6 a 20` chunks com reranking forte.
- Motivo: reduzir contradicao entre fontes e evitar perda de informacao por *lost in the middle*.

## Riscos por tipo de fonte e mitigacao

- **PDF com tabelas complexas:** risco de quebrar semantica linha/coluna -> usar extracao com preservacao de layout e chunk tabular estruturado.
- **PDF escaneado (OCR):** risco de erro numerico e texto truncado -> OCR com score de confianca, normalizacao e revisao assistida em trechos criticos.
- **Wiki com links/macros:** risco de resposta parcial fora de contexto -> ingestao orientada a grafo (parent/child/links) e captura de macro renderizada.
- **Planilhas com formulas:** risco de resposta sem logica de calculo -> indexar conteudo de negocio + lineage de formulas (dependencia entre abas/celulas).

## Ponto critico de negocio: PROC-042 v1 x v2

- Coexistencia de versoes gera risco direto em preco, prazo e desconto informados ao cliente.
- Diferencas relevantes:
  - multiplicadores e fatores de peso diferentes;
  - prazo adicional (`+2` dias na v1 vs `+3` dias na v2);
  - descontos por volume (negociacao na v1 vs regra automatica na v2);
  - regra transitoria na v2 (data de 01/12/2023).
- Regra de governanca recomendada: retrieval com filtro por `versao + data do chamado`, bloqueando mistura de chunks conflitantes na mesma resposta.

## Arquitetura recomendada (alto nivel)

- Ingestao estruturada por tipo de fonte (PDF, OCR, wiki, planilhas).
- Indexacao hibrida (lexica + vetorial) com metadados obrigatorios: `documento`, `versao`, `vigencia`, `data_emissao`, `tipo_fonte`, `confianca_ocr`.
- Retrieval em duas etapas: busca hibrida -> reranker cross-encoder -> montagem de contexto anti-*lost in the middle*.
- Resposta com citacoes e politica de "nao encontrado" para lacunas documentais.

## Recomendacao final para diretoria

- Aprovar o projeto com execucao em 3 fases:
  1. **Fase 1 (fundacao):** ingestao, indexacao e governanca de versoes.
  2. **Fase 2 (piloto):** atendimento com escopo controlado e metricas de qualidade.
  3. **Fase 3 (go-live):** expansao com monitoramento de risco e melhoria continua.
- KPI primario de sucesso: reduzir tempo medio de busca por chamado de `12 min` para `< 2 min` sem aumentar inconsistencias de resposta.

