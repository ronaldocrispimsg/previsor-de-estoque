# Roteiro e Estrutura da Apresentação Final — MVP Previsor de Estoque

Este documento consolida todo o material estratégico, gerencial, financeiro, técnico e comercial para as duas etapas de apresentação da disciplina de **Gerência de Projetos (IFNMG — Campus Januária)**:
- **1ª Parte (02/12 e 03/12):** Apresentação para a turma (Banca de Teste e Validação).
- **2ª Parte (10/12):** Apresentação para os professores avaliadores (Banca Final).

---

## 1. Informações da Empresa (Grupo de Desenvolvimento)

- **Empresa / Grupo:** Predikta Data Solutions
- **Instituição:** Instituto Federal do Norte de Minas Gerais (IFNMG) — Campus Januária
- **Curso:** Bacharelado em Sistemas de Informação — Disciplina de Gerência de Projetos (Prof. João Pedro)
- **Área de Atuação:** Tecnologia da Informação, Análise de Dados, Previsão de Demanda e Apoio à Gestão de Estoque.
- **Público-Alvo:** Pequenos e médios supermercados.
- **Equipe e Responsabilidades:**
  - **João Pedro** — *Líder de Projeto e Negócios*: gestão, cronograma, controle de escopo, riscos e alinhamento de negócio.
  - **Rafael** — *Desenvolvedor Front-end, UX e Cientista de Dados*: interface web do gestor, dashboards, gráficos de tendências, modelo preditivo, análise de métricas e sazonalidade.
  - **Ronaldo Crispim** — *Desenvolvedor Back-end e Integrador Técnico*: banco de dados, APIs REST, integração entre camadas, padronização de produção, testes automatizados e empacotamento do MVP.

---

## 2. Objetivos Principais

### 2.1 Objetivo Principal da Empresa
Transformar dados históricos brutos de vendas em informações inteligentes, acessíveis e acionáveis para auxiliar pequenos e médios supermercados na tomada de decisões estratégicas, reduzindo desperdícios e maximizando a disponibilidade de produtos.
- **Visão:** Ser referência em soluções acessíveis para previsão de demanda no varejo alimentar.
- **Valores:** Uso estratégico dos dados, inovação, eficiência, transparência, segurança, facilidade de uso e foco no cliente.

### 2.2 Objetivo Principal do Software (MVP — Previsor de Estoque)
Substituir a gestão puramente reativa (baseada em *feeling* ou apenas na contagem do que já acabou) por uma **gestão preditiva orientada a dados**, permitindo ao gestor **antecipar a demanda antes que o problema aconteça** (ruptura na gôndola ou excesso de capital imobilizado/vencimento).

---

## 3. Planejamento e Histórico de Mudanças

### 3.1 Escopo Definido
- **Incluído no MVP (Entregue e Funcional):**
  - Autenticação de operador (`admin@admin.com` / `admin`).
  - Banco de dados relacional (`PRODUTO`, `VENDA`, `PREVISAO`, `USUARIO`).
  - Ingestão de vendas avulsas e importação em lote via CSV com higienização automática (`data_cleaner.py`).
  - Motor de previsão de demanda (horizontes de 7, 15 e 30 dias) com variáveis de dia da semana, ciclo do mês, promoções e sazonalidade.
  - Análise de sazonalidade anual (12 meses) para datas comemorativas.
  - Painel de alertas automáticos (`RUPTURA`, `ATENCAO`, `EXCESSO`, `EQUILIBRADO`) e reposição rápida.
- **Fora do Escopo Inicial (Mantido conforme planejado):**
  - Frente de caixa / PDV, emissão fiscal (NF-e/NFC-e), controle financeiro/contábil completo e compra automática integrada a fornecedores.

### 3.2 Mudanças Executadas Durante o Projeto
1. **Especialização de Nicho (após 1ª apresentação):** O escopo deixou de ser previsão de demanda genérica e passou a focar estritamente em **pequenos e médios supermercados**, permitindo calibrar regras de negócio reais (ciclo salarial do início do mês, picos de fim de semana e datas festivas do varejo alimentar).
2. **Definição de Arquitetura 100% Web:** Priorizou-se uma aplicação web responsiva acessível via navegador, postergando aplicativo mobile para fases futuras.
3. **Evolução da Estrutura da Equipe:** Separação clara entre Gestão/Negócios, Back-end/Dados, Front-end/Métricas e Integração Técnica.
4. **Refinamento do MVP para Padrão Corporativo:**
   - Remoção de elementos didáticos/visuais redundantes na interface, adotando layout direto ao ponto em 6 abas: `Início`, `Estoque`, `Vendas`, `Previsão`, `Análise de Sazonalidade` e `Alertas`.
   - Implementação de inicialização limpa do banco (apenas usuário `admin`), com carga de histórico de 180 dias sob demanda via CLI (`scripts/popular_dados.py`) ou botão na interface.
   - Adoção de validação temporal cega (*Holdout*) para evitar vazamento de dados (*data leakage*) na aferição de precisão do modelo.

---

## 4. Tempo de Produção e Custos

### 4.1 Tempo de Produção (Cronograma Executado: Meses 8 a 12 — ~5 meses)
Conforme planejado no Relatório Mensal 1 e nos slides de acompanhamento, a execução foi estruturada em 8 marcos principais entre agosto (Mês 8) e dezembro (Mês 12):

| Período | Etapas Executadas | Entregáveis |
| :--- | :--- | :--- |
| **Mês 8 (Agosto)** | 1. Definição da ideia; 2. Pesquisa de mercado | Escopo, estudo de mercado e público-alvo (supermercados). |
| **Mês 9 (Setembro)** | 3. Banco de dados; 4. Desenvolvimento inicial | Modelagem relacional (`Produto`, `Venda`, `Previsão`) e API FastAPI. |
| **Mês 10 (Outubro)** | 5. Modelo preditivo; 6. Dashboard | Decomposição sazonal, métricas e interface web SPA. |
| **Mês 11 (Novembro)** | 7. Testes; Refinamento corporativo | Suíte com 19 testes automatizados (`pytest`), ingestão CSV e validação *Holdout*. |
| **Mês 12 (Dezembro)** | 8. Finalização e Bancas (02–03/12 e 10/12) | Release `v1.0`, documentação técnica e apresentações finais. |

### 4.2 Custos do Projeto
Por utilizar ferramentas gratuitas e de código aberto (Python, FastAPI, SQLite, Tailwind CSS, Chart.js) e infraestrutura própria da equipe:
- **Custo Total Estimado de Infraestrutura/Domínio:** **R$ 0,00 a R$ 210,00** (dependendo apenas de contratação opcional de hospedagem/domínio).
- **Custo em Desenvolvimento Local/Acadêmico:** **R$ 0,00** (mão de obra acadêmica e estações pessoais dos integrantes).

---

## 5. Resultados Quantificados (Evidências Reais do MVP)

| Indicador | Resultado Quantificado | Como é Comprovado |
| :--- | :--- | :--- |
| **Redução Potencial de Perdas / Receita em Risco** | **Até 18%** (referência de estudo) / **Cálculo dinâmico no painel** | No estudo do projeto estima-se até 18% de redução de perdas; no painel (`Início`), calcula-se dinamicamente o % da receita em risco dos alertas de ruptura (15d) frente ao faturamento dos últimos 30 dias. |
| **Acurácia Estimada do Modelo** | **62,4% a 84,6%** (média **76,8%** na base demo) | Calculada via *holdout* temporal cego ($\max(50\%, 100\% - \text{MAPE})$), acompanhada de **MAE**, **RMSE** e **MAPE** (`null` / `"sem dados"` quando sem histórico). |
| **Cobertura Sazonal Mapeada** | **4 grandes ciclos:** Páscoa (**3,8x**), Natal (**3,2x**), Festa Junina (**2,6x**), Verão (**1,9x**) | Curvas mensais de 12 meses com cálculo direto da **Receita em Risco (R$)** por produto. |
| **Confiabilidade Técnica (Testes)** | **19 / 19 testes aprovados (100%)** | Suíte automatizada via `pytest -v` validando modelos, previsão sem *data leakage*, ingestão CSV e API REST. |
| **Horizontes de Simulação** | **7, 15 e 30 dias** + intervalo de confiança de **95%** | Projeção diária com simulação de elasticidade promocional (**-15% preço -> +45% volume**). |
| **Custo de Implantação do MVP** | **R$ 0,00 a R$ 210,00** | Stack 100% *open source*, executável localmente ou em servidor leve via `scripts/run.py`. |

---

## 6. Pitch Comercial — Como Vender o Produto

> **Abertura (A Dor do Cliente):**
> *"Todo dono de pequeno ou médio supermercado já passou por duas situações que doem direto no caixa: chegar na semana da Páscoa ou do Natal sem chocolate e panetone na gôndola porque subestimou a procura — perdendo vendas para o concorrente — ou comprar demais um item perecível e vê-lo vencer no depósito. Hoje, a maioria ainda decide compra no 'olhômetro'."*
>
> **A Solução (Proposta de Valor):**
> *"O **Previsor de Estoque** pega o histórico que o supermercado já gera no caixa, limpa inconsistências automaticamente e transforma esses números em decisão de compra. Ele calcula quanto você vai vender nos próximos 7, 15 ou 30 dias, considera fim de semana, início do mês, promoções e datas festivas, e avisa exatamente quanto comprar e quanto dinheiro está em risco se você não repuser a tempo."*
>
> **Fechamento (ROI e Acessibilidade):**
> *"Sistemas corporativos tradicionais custam caro e exigem meses de implantação. Nossa solução roda direto no navegador, foi construída com tecnologia leve de baixo custo (R$ 0 a R$ 210) e pode reduzir em até 18% as perdas de estoque. Não vendemos apenas gráficos: vendemos previsibilidade para o supermercado comprar certo, vender mais e perder menos."*

---

## 7. Estrutura das Duas Partes da Apresentação

### 1ª Parte — Apresentação para a Turma / Banca de Teste (Dias 02/12 e 03/12)
**Objetivo:** Validar clareza da narrativa, fluidez da demonstração ao vivo do MVP e coletar críticas construtivas dos colegas antes da banca final.

| Ordem | Slide / Bloco | Conteúdo-Chave | Tempo Sugerido |
| :---: | :--- | :--- | :---: |
| 1 | **Abertura e Empresa** | Predikta Data Solutions, equipe (João Pedro, Rafael e Ronaldo Crispim) e foco em pequenos/médios supermercados. | 1 min |
| 2 | **Problema & Pitch** | Excesso vs. Ruptura na gôndola; por que o "feeling" custa caro; frase-chave: *"Antecipar a demanda antes que o problema aconteça"*. | 2 min |
| 3 | **Planejamento & Mudanças** | O que mudou desde a 1ª apresentação (nicho definido, protótipo 100% Web, divisão da equipe, refinamento corporativo do MVP). | 2 min |
| 4 | **Demo ao Vivo do MVP** | Percorrer as 6 abas no navegador (Login -> Popular Base -> `Início` -> `Estoque` -> `Vendas` CSV -> `Previsão` -> `Análise de Sazonalidade` -> `Alertas`). | 6 min |
| 5 | **Custos, Prazos e Resultados** | Cronograma (Meses 8–12), custos (R$ 0–210), 18% redução de perdas (referência), 19/19 testes, métricas MAE/RMSE/MAPE. | 2 min |
| 6 | **Coleta de Feedback** | Perguntas da turma para identificar pontos de melhoria visual ou de discurso para o dia 10/12. | 2 min |

---

### 2ª Parte — Apresentação para Professores Avaliadores / Banca Final (Dia 10/12)
**Objetivo:** Defesa executiva, gerencial e técnica completa do projeto, demonstrando domínio de Gerência de Projetos (escopo, prazo, custo, risco, qualidade, mudanças) e entrega de um MVP real em produção (`v1.0`).

| Ordem | Slide / Bloco | Conteúdo-Chave | Tempo Sugerido |
| :---: | :--- | :--- | :---: |
| 1 | **Identificação Corporativa** | Predikta Data Solutions: missão, visão, valores, organograma e papéis executados na prática. | 1,5 min |
| 2 | **Objetivos & Mercado (Pitch)** | Objetivo da empresa vs. objetivo do software; venda do produto (dor do supermercadista, diferencial preditivo e acessibilidade). | 2 min |
| 3 | **Gestão de Escopo e Mudanças** | Escopo entregue vs. fora de escopo; justificativa técnica e estratégica de todas as mudanças realizadas ao longo dos 5 meses. | 2,5 min |
| 4 | **Cronograma, Custos e Riscos** | Linha do tempo real (Meses 8 a 12), orçamento (R$ 0,00 a R$ 210,00) e como os riscos (dados sujos, *data leakage*, atrasos) foram mitigados no código (`data_cleaner.py`, *Holdout*). | 2,5 min |
| 5 | **Arquitetura e Motor Preditivo** | Stack (FastAPI, SQLAlchemy, SQLite, Tailwind, Chart.js), decomposição multiplicativa + EMA, Ponto de Pedido ($P = \bar{d} \cdot L + S_{\text{seg}}$) e sazonalidade em 12 meses. | 2 min |
| 6 | **Demo Completa do MVP (`v1.0`)** | Demonstração fluida sem interrupções: simulação de promoção (-15%), geração de previsão com IC 95%, impacto financeiro na Páscoa/Natal e reposição com 1 clique nos Alertas. | 3 min |
| 7 | **Resultados Quantificados & Encerramento** | 19/19 testes aprovados, acurácia aferida (média 76,8% na base demo), receita em risco calculada ao vivo, ROI frente ao custo quase zero e arguição da banca. | 1,5 min |

---

## 8. Roteiro Prático para Demonstração ao Vivo (Checklist Técnico)

Antes de subir para apresentar nos dias **02/12, 03/12 e 10/12**:

1. **Subir o servidor:**
   ```bash
   source .venv/bin/activate
   python3 scripts/run.py
   ```
2. **Garantir base populada para a demonstração (ou mostrar o sistema limpo e popular ao vivo):**
   ```bash
   python3 scripts/popular_dados.py --force
   ```
   *(Ou clicar em **"Popular Base de Dados"** no canto superior direito após o login).*
3. **Acessar no navegador:** `http://localhost:8080` (ou `8000`) — Login: `admin@admin.com` / `admin`.
4. **Sequência sugerida de cliques na Demo:**
   - **Aba `Início`:** Mostrar os KPIs, gráfico de evolução e Top 5 em risco.
   - **Aba `Estoque`:** Filtrar por categoria e demonstrar o Ponto de Pedido calculado automaticamente.
   - **Aba `Vendas`:** Mostrar o histórico e o botão de download/upload de CSV (destacando o descarte de linhas inválidas).
   - **Aba `Previsão`:** Selecionar *"Ovo de Páscoa Crocante 250g"* ou *"Cerveja Pilsen Lata 350ml"*, alternar horizonte (15 / 30 dias), marcar *"Simular Promoção (-15%)"* e mostrar a Decomposição dos Fatores + MAE/RMSE/MAPE.
   - **Aba `Análise de Sazonalidade`:** Clicar em **Páscoa** ou **Natal**, mostrar a curva anual de 12 meses e a **Receita em Risco (R$)**.
   - **Aba `Alertas`:** Mostrar os itens em **RUPTURA** e clicar em **Repor** para provar a atualização em tempo real no banco de dados.
