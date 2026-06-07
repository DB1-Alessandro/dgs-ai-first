# Analise Tecnica de Viabilidade do Assistente NovaTech (Baseada em PROC-042 v2)

## 1) Contexto e premissas

- Cenario: base documental distribuida entre SharePoint (~800 docs), Confluence (~400 paginas) e planilhas de referencia.
- Objetivo do assistente: responder com fundamentacao documental e citacao de fonte.
- Nesta analise, a referencia de frete especial e somente `PROC-042-v2-frete-especial-revisado.md`.
- Regra de estimativa de tokens solicitada: `tokens ~= palavras / 0.75`.

## 2) Viabilidade tecnica geral

A solucao e tecnicamente viavel com RAG corporativo em Azure, mas a qualidade depende de ingestao estruturada e de controle de versao/temporalidade na recuperacao. A v2 adiciona regras transitorias e descontos por volume que aumentam a complexidade de retrieval e raciocinio.

## 2.1) Pontos fracos da versao anterior (feedback incorporado)

- A estimativa de volume estava pontual demais (`6,27M`) e sem faixa de incerteza para discovery.
- O risco de permissao/acesso (ACL) entre SharePoint, Confluence e indice nao estava explicito.
- O esforco de OCR, limpeza de tabelas e reprocessamento mensal foi subestimado.
- Faltou detalhar risco de latencia sob pico operacional e concorrencia de consultas.
- Faltou plano minimo de avaliacao continua (retrieval, groundedness, contradicao e cobertura).

## 3) Desafios de RAG por tipo de fonte

| Fonte | Desafio principal no pipeline | Impacto na qualidade da resposta | Estrategia de tratamento recomendada |
|---|---|---|---|
| PDFs com tabelas complexas (15+ colunas) | Extracao simples perde relacao cabecalho-celula e hierarquia da tabela | Erro em multiplicadores/faixas e respostas com numeros fora do contexto correto | Extracao com preservacao de layout, serializacao estruturada (JSON/Markdown tabular), chunk por bloco logico (cabecalho + linhas), metadados de versao e data |
| PDFs escaneados (OCR necessario) | OCR gera ruido em valores numericos e unidades | Risco de resposta incorreta em preco/prazo e perda de excecoes | OCR com medicao de confianca por trecho, revisao assistida para trechos criticos, normalizacao numerica e deduplicacao de texto |
| Wiki Confluence com links internos e macros customizadas | Dependencias entre paginas e macros nao renderizadas em export bruto | Respostas parciais, sem condicoes ou excecoes relevantes | Ingestao orientada a grafo + renderizacao de macro; indexacao com contexto de navegacao (`parent`, `children`, `linked_to`) e expansao de retrieval por vizinhanca |
| Planilhas com formulas interdependentes | Regras de negocio estao na formula, nao no texto | Assistente pode explicar o "valor" sem explicar o "por que" | Indexar semantica de negocio + lineage de formulas; criar chunks por KPI/regra com rastreio de dependencia entre abas e celulas-chave |

## 4) Impacto do gerenciamento de contexto (janela do LLM)

No cenario NovaTech, o gargalo principal nao e capacidade bruta de armazenamento, e selecao de contexto por pergunta. Mesmo com 128K de janela, respostas pioram quando entram muitos chunks medianos, com informacao critica no meio e competindo com historico e instrucoes (efeito *lost in the middle*).

## 5) Estimativa aproximada de tamanho da base em tokens

### 5.1 Premissas

- PDFs: `800 docs x 10 paginas/doc = 8.000 paginas`.
- Para reduzir otimismo, considerar faixa de `350 a 700 palavras/pagina`.
- Wiki: `400 paginas x 1.500 palavras` (dado fornecido).
- Planilhas: adotar faixa de `2.000 a 6.000 palavras equivalentes/planilha` apos extracao de conteudo util e dependencias de formulas.

### 5.2 Calculo

- **Cenario base (referencia anterior):**
  - PDFs: `8.000 x 500 = 4.000.000 palavras` -> `5.333.333 tokens`.
  - Wiki: `400 x 1.500 = 600.000 palavras` -> `800.000 tokens`.
  - Planilhas: `50 x 2.000 = 100.000 palavras` -> `133.333 tokens`.
  - **Total base:** `6.266.666 tokens` (aprox. `6,27M`).

- **Cenario conservador (mais realista para discovery):**
  - PDFs: `8.000 x 700 = 5.600.000 palavras` -> `7.466.666 tokens`.
  - Wiki: `600.000 palavras` -> `800.000 tokens`.
  - Planilhas: `50 x 6.000 = 300.000 palavras` -> `400.000 tokens`.
  - **Total conservador:** `8.666.666 tokens` (aprox. `8,67M`).

- **Cenario minimo (piso tecnico):**
  - PDFs: `8.000 x 350 = 2.800.000 palavras` -> `3.733.333 tokens`.
  - Wiki: `600.000 palavras` -> `800.000 tokens`.
  - Planilhas: `50 x 2.000 = 100.000 palavras` -> `133.333 tokens`.
  - **Total minimo:** `4.666.666 tokens` (aprox. `4,67M`).

Observacao: ruido de OCR, serializacao tabular e expansao de formulas podem inflar o volume util em 10% a 30%.

## 6) Orcamento de contexto (GPT-4o 128K)

- Janela total: `128.000 tokens`.
- System prompt + instrucoes: `~2.000 tokens`.
- Orcamento teorico restante: `126.000 tokens`.
- Com chunks de `~500 tokens`: `126.000 / 500 = 252` chunks (maximo teorico).

### Leitura pratica

- O limite teorico nao deve ser usado como meta operacional.
- Em producao, parte da janela e consumida por pergunta, historico, politicas de resposta e output.
- Reserva pratica recomendada:
  - `10K a 25K` tokens para contexto recuperado;
  - `2K a 6K` para pergunta + historico util;
  - `1K a 3K` para resposta/citacoes.
- Faixa recomendada de chunks por query: `8 a 30` (em geral), com alvo operacional de `8 a 16` em perguntas simples e `16 a 30` em multi-documento.
- Acima disso, cresce custo, latencia e risco de contradicao/lost in the middle.

## 7) Estrategia de chunking recomendada (v2)

1. **Chunking semantico por unidade de decisao**
   - Para v2, manter juntas regra principal + condicoes de desconto + transicao temporal quando o tema for frete.
2. **Tamanho alvo de 350-600 tokens (overlap 10%-15%)**
   - Evita fragmentar regras numericas e reduz repeticao inutil.
3. **Metadados essenciais para controle temporal e de versao**
   - `documento`, `versao`, `data_emissao`, `vigencia_inicio`, `vigencia_fim`, `regra_transitoria`, `tipo_fonte`.
4. **Montagem de contexto anti-lost-in-the-middle**
   - Posições de maior peso: inicio e fim do contexto para as regras-chave.
   - Context pack sugerido: (a) formula/multiplicador/fator, (b) prazo, (c) descontos, (d) regra transitoria.
5. **Retrieval com filtro temporal + reranking**
   - Primeiro filtrar por janela temporal do chamado (ex.: antes/depois de 01/12/2023), depois rerankear semanticamente.

## 8) Implicacoes especificas de usar PROC-042 v2 como referencia

- Regras de frete especial consideradas: fator de peso `1.0/1.15/1.4`, prazo adicional `+3 dias`, descontos automaticos (`8+` fretes: `5%`; `15+`: `10%`) e disposicao transitoria de data.
- Se o pipeline trouxer chunks da v1 por engano, ha risco de:
  - responder prazo menor (`+2`) quando deveria ser `+3`;
  - ignorar desconto automatico por volume;
  - usar multiplicadores antigos e gerar divergencia de preco.
- Mitigacao: retrieval com filtro por versao e por data do chamado, com regra explicita para casos em transicao.

## 9) Conclusao objetiva

A viabilidade tecnica e alta, mas para a variante baseada em `PROC-042 v2` o ponto critico e a governanca temporal da regra. Sem filtro por data/versao, o assistente pode misturar v1 e v2 e comprometer preco, prazo e politica de desconto na resposta ao cliente.

## 10) Riscos adicionais nao considerados inicialmente (agora incorporados)

- **Seguranca e acesso:** o indice precisa respeitar ACL de origem para impedir exposicao indevida entre areas/clientes.
- **Governanca de atualizacao:** sem ingestao incremental + trilha de auditoria, respostas ficam desatualizadas apos mudancas mensais.
- **Observabilidade:** necessario painel com `precision@k`, taxa de citacao valida, contradicao entre versoes e taxa de "nao encontrado".
- **Operacao e latencia:** com ~`320` chamados/dia e ~`60%` consultivos, picos podem degradar UX sem cache, controle de concorrencia e limites de contexto.
- **Risco temporal especifico da v2:** consultas proximas a janelas de transicao exigem filtro por data do chamado, senao a resposta pode aplicar regra errada de preco/prazo/desconto.

