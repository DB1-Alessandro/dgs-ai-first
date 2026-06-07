# Analise Tecnica de Viabilidade do Assistente NovaTech (Baseada em PROC-042 v1)

## 1) Contexto e premissas

- Cenario: base documental distribuida entre SharePoint (~800 docs), Confluence (~400 paginas) e planilhas de referencia.
- Objetivo do assistente: responder com fundamentacao documental e citacao de fonte.
- Nesta analise, a referencia de frete especial e somente `PROC-042-frete-especial-v1.md`.
- Regra de estimativa de tokens solicitada: `tokens ~= palavras / 0.75`.

## 2) Viabilidade tecnica geral

A solucao e tecnicamente viavel com arquitetura RAG em Azure (ingestao + indexacao hibrida + reranking + geracao com citacoes), mas exige tratamento por tipo de fonte e governanca de versao para evitar contradicoes e respostas inconsistentes.

## 2.1) Pontos fracos da versao anterior (feedback incorporado)

- A estimativa de volume estava pontual demais (`6,27M`) e sem faixa de incerteza.
- O texto nao destacava explicitamente risco de controle de acesso (SharePoint/Confluence) e vazamento de informacao por permissao indevida no retrieval.
- A analise subestimava o custo operacional de OCR/reprocessamento mensal em documentos escaneados e tabelas complexas.
- Faltou risco de desempenho em pico de atendimento (latencia por consulta e concorrencia), mesmo com volume diario moderado.
- Faltou plano minimo de avaliacao continua (qualidade de retrieval, groundedness, taxa de contradicao e cobertura de perguntas sem resposta).

## 3) Desafios de RAG por tipo de fonte

| Fonte | Desafio principal no pipeline | Impacto na qualidade da resposta | Estrategia de tratamento recomendada |
|---|---|---|---|
| PDFs com tabelas complexas (15+ colunas) | Extracao linear perde semantica de linha/coluna e cabecalhos hierarquicos | Risco de trocar colunas (ex.: regiao, faixa de peso, prazo), calculo incorreto e citacao enganosa | Usar parser com preservacao de layout (ex.: Azure Document Intelligence), converter tabela para representacao estruturada (JSON/Markdown com schema), chunk por "bloco de tabela" com cabecalho repetido e metadados (`regiao`, `faixa_peso`, `versao`) |
| PDFs escaneados (OCR necessario) | OCR com ruido (caracteres, numeros, separadores decimais) e baixa confianca em trechos criticos | Respostas numericas erradas, perda de excecoes e alucinacao por texto truncado | Pipeline OCR com score de confianca por bloco; fallback humano para blocos abaixo do limiar; normalizacao de numeros; armazenar imagem+texto e citar nivel de confianca quando aplicavel |
| Wiki Confluence com links internos e macros customizadas | Conteudo depende de navegacao (parent/child, links) e de macros nao renderizadas no export simples | Respostas incompletas (sem pre-condicoes), perda de contexto e de regras "escondidas" em macro | Crawl orientado a grafo: capturar pagina, arvore, links de dependencia e output renderizado de macro; indexar com metadados de relacionamento (`page_id`, `parent`, `linked_to`) e usar retrieval por expansao de vizinhanca |
| Planilhas com formulas interdependentes | Texto da celula nao explica regra; valor depende de cadeia de formulas e abas | Assistente responde valor sem explicar logica ou usa formula fora de contexto | Dupla indexacao: (a) camada semantica de negocio (abas, campos, definicoes), (b) camada de calculo (formula lineage/grafo de dependencia); gerar "chunks de regra" por metrica e "chunks de excecao" por aba |

## 4) Impacto do gerenciamento de contexto (janela do LLM)

A qualidade final depende de quatro fatores: relevancia dos chunks, quantidade de chunks no contexto, posicao dos chunks no prompt e competicao com outros elementos (system prompt, historico, instrucoes e pergunta atual). Em bases heterogeneas como a da NovaTech, o erro mais comum nao e falta de dado, e sim dado certo fora de posicao util (efeito *lost in the middle*) ou conflito entre fontes.

## 5) Estimativa aproximada de tamanho da base em tokens

### 5.1 Premissas

- PDFs: `800 docs x 10 paginas/doc = 8.000 paginas`.
- Para reduzir otimismo, considerar faixa de `350 a 700 palavras/pagina` (variacao por densidade textual e estrutura tabular).
- Wiki: `400 paginas x 1.500 palavras` (dado fornecido).
- Planilhas: sem media fornecida; adotar faixa de `2.000 a 6.000 palavras equivalentes/planilha` apos extracao de cabecalhos, observacoes, formulas e dependencias.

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

Observacao: OCR ruidoso, serializacao de tabela e expansao de formulas podem inflar o volume util em 10% a 30%.

## 6) Orcamento de contexto (GPT-4o 128K)

- Janela total: `128.000 tokens`.
- System prompt + instrucoes: `~2.000 tokens`.
- Orcamento teorico restante: `126.000 tokens`.
- Com chunks de `~500 tokens`: `126.000 / 500 = 252` chunks (limite teorico).

### Leitura pratica

- Esse limite nao deve ser usado integralmente para retrieval.
- Em operacao real, parte do contexto e ocupada por pergunta, historico, instrucoes de resposta e output.
- Reserva pratica recomendada:
  - `10K a 25K` tokens para contexto recuperado;
  - `2K a 6K` para pergunta + historico util;
  - `1K a 3K` para resposta/citacoes.
- Faixa recomendada de chunks por query: `8 a 30` (em geral), com alvo operacional de `8 a 16` em perguntas simples e `16 a 30` em multi-documento.
- Acima disso, cresce custo, latencia e risco de contradicao/lost in the middle.

## 7) Estrategia de chunking recomendada (v1)

1. **Chunking semantico por secao e tipo de conteudo**
   - Politicas/procedimentos: chunk por secao normativa completa.
   - Tabelas: chunk por sub-tabela (cabecalho + linhas relacionadas), evitando quebrar linha de regra.
   - Planilhas: chunk por metrica/regra de negocio e por excecoes.
2. **Tamanho alvo de 350-600 tokens com overlap baixo (10%-15%)**
   - Overlap pequeno evita duplicacao excessiva e melhora diversidade no top-k.
3. **Metadados obrigatorios para filtragem**
   - `documento`, `versao`, `tipo_fonte`, `data_emissao`, `vigencia`, `criticidade`, `confianca_ocr`.
4. **Empacotamento anti-lost-in-the-middle**
   - Ordenar contexto: (a) regra principal, (b) excecoes, (c) evidencias secundarias.
   - Colocar os 2 chunks mais relevantes no inicio e 1 no final do contexto.
5. **Retrieval em duas etapas**
   - Busca hibrida (BM25 + vetorial) -> reranker cross-encoder -> montagem final de contexto.

## 8) Implicacoes especificas de usar PROC-042 v1 como referencia

- Regra de frete especial considerada: multiplicadores v1, fator de peso `1.0/1.2/1.5`, prazo adicional `+2 dias`, desconto apenas por negociacao comercial (>10/mês).
- Se o pipeline recuperar acidentalmente chunks da v2, ha risco de:
  - aplicar multiplicadores mais altos (resposta de valor divergente);
  - responder prazo `+3 dias` em vez de `+2`;
  - aplicar descontos automaticos (5%/10%) que nao existem na v1.
- Mitigacao: filtro rigido por versao (`PROC-042-v1`) na camada de retrieval para perguntas de frete nesta variante do assistente.

## 9) Conclusao objetiva

A viabilidade tecnica e alta, desde que a arquitetura trate layout/OCR/relacionamentos/formulas como problemas de ingestao de primeira classe e aplique governanca de versao no retrieval. Para o assistente baseado em `PROC-042 v1`, a prioridade e impedir mistura com a v2, pois o impacto operacional e imediato em preco e prazo informados ao cliente.

## 10) Riscos adicionais nao considerados inicialmente (agora incorporados)

- **Seguranca e acesso:** o indice de busca deve respeitar ACL por documento (SharePoint/Confluence) para evitar exposicao indevida de conteudo.
- **Governanca de atualizacao mensal:** sem reprocessamento incremental e trilha de auditoria, o assistente responde com base desatualizada.
- **Observabilidade e qualidade:** necessario painel com metricas de `precision@k`, taxa de citacao valida, contradicao entre fontes e taxa de "nao encontrado".
- **Operacao e latencia:** com ~`320` chamados/dia e ~`60%` consultivos, o sistema precisa suportar picos sem degradar UX (meta de resposta curta e consistente).
- **Politica para lacunas documentais:** para temas sem cobertura formal (ex.: pontos hoje apenas no FAQ), resposta deve sinalizar incerteza e encaminhamento, sem inferencia forte.

