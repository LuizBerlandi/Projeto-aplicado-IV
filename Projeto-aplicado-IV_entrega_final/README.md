# Análise de Séries Temporais da Criminalidade no Estado do Rio de Janeiro

Projeto Aplicado IV — Ciência de Dados — Universidade Presbiteriana Mackenzie
**Diagnóstico da segurança pública à luz do ODS 16 (Paz, Justiça e Instituições Fortes)**

## 📌 Sobre o projeto

Produto analítico baseado em séries temporais para **descrever, compreender e projetar** a evolução da criminalidade no estado do Rio de Janeiro, com dados públicos do Instituto de Segurança Pública (ISP-RJ) — base `BaseDPEvolucaoMensalCisp.csv`, série mensal por delegacia (CISP) de jan/2003 a out/2026.

**Pergunta central:** como a criminalidade no estado evoluiu ao longo do tempo, e quais padrões, tendências e sazonalidades podem ser identificados e projetados a partir desses indicadores?

## 👥 Equipe

- Luiz Berlandi Neto — RA 10724617
- Igor Eduardo Dallan do Couto — RA 10748144
- Pedro Henrique Trichez — RA 10728798

## 🗂️ Estrutura do repositório

```
├── Projeto_Final_Criminalidade_RJ.ipynb   # notebook final: texto do projeto + código (executável)
├── app/painel.py                          # painel analítico interativo (Streamlit)
├── data/BaseDPEvolucaoMensalCisp.csv      # base do ISP-RJ usada na entrega final
├── outputs/                               # tabelas geradas pelo notebook (métricas, rupturas, projeção...)
├── figs/                                  # figuras geradas pelo notebook
├── docs/                                  # documentos das etapas, slides e roteiro do vídeo
└── requirements.txt
```

## ▶️ Como reproduzir

```bash
pip install -r requirements.txt
jupyter nbconvert --to notebook --execute Projeto_Final_Criminalidade_RJ.ipynb --inplace   # ~2 min
streamlit run app/painel.py
```

Se `data/BaseDPEvolucaoMensalCisp.csv` não existir, o notebook baixa a versão mais recente do portal ISPdados (os números podem mudar levemente com novas versões da base).

## 🧭 Pipeline

| Etapa | O que faz | Ferramentas |
|---|---|---|
| 1. Coleta | Leitura do CSV (separador `;`) | pandas |
| 2. Tratamento | Datas, unificação de regiões, nulos/duplicatas/negativos, agregação estado e região | pandas |
| 3. Exploração | Evolução, estatísticas, comparação regional, índice sazonal, correlações em nível e diferenciadas | matplotlib, seaborn |
| 4. Decomposição e rupturas | STL + partição ótima (Bai-Perron/programação dinâmica) com número de quebras por BIC | statsmodels, ruptures |
| 5. Modelagem | Ingênuo sazonal, SARIMA (variações), Prophet e combinação; teste nos últimos 12 meses e origem móvel 5 × 12 meses | statsmodels, prophet |
| 6. Produto | Projeção de 12 meses e painel interativo | streamlit |

## 📊 Principais resultados

**Tendências (2003 → 2025):** letalidade violenta −51,7% (8.054 → 3.892), homicídio doloso −57,1%, roubos −57,5% desde o pico de 2018 — mas **furtos +57,3%, com 2025 sendo o maior total anual da série**. O Interior teve a menor queda regional da letalidade (−18,6%, contra −56% a −74% nas demais regiões).

**Decomposição:** séries dominadas pela tendência (força 0,80–0,94); sazonalidade moderada só nos crimes contra a vida (letalidade 0,49; picos em março e janeiro).

**Rupturas na letalidade violenta:** mar/2008, abr/2010, abr/2016, out/2018, mai/2020 e jul/2023 — próximas ao início das UPPs, à crise fiscal e à pandemia (associação temporal, não causal).

**Modelagem (letalidade violenta, validação em origem móvel 5 × 12 meses):**

| Modelo | MAE | MAPE (%) | Ganho de MAE sobre o ingênuo |
|---|---|---|---|
| **Combinação SARIMA + Prophet** | **34,56** | **10,18** | **31,1%** |
| SARIMA D=0 + intervenções | 35,33 | 10,64 | 29,6% |
| Prophet | 37,84 | 11,11 | 24,5% |
| SARIMA base (Etapa 3) | 42,97 | 13,24 | 14,3% |
| Ingênuo sazonal | 50,15 | 15,36 | — |

**Projeção (nov/2026–out/2027):** 3.206 mortes por letalidade violenta, 9,4% abaixo dos 12 meses anteriores (3.539).

Detalhes, limitações e melhorias futuras estão nas seções 10 e 11 do notebook.

## 🎥 Vídeo de apresentação

🔗 *(inserir link do YouTube)*

## 🧭 Etapas do projeto

- [x] **Etapa 1:** formação do grupo, tema, base de dados e documentação inicial
- [x] **Etapa 2:** referencial teórico, pipeline e cronograma
- [x] **Etapa 3:** implementação parcial (exploração, pré-processamento e modelo base)
- [x] **Etapa 4:** implementação final, análise crítica, apresentação e documentação

## 📚 Fonte dos dados

INSTITUTO DE SEGURANÇA PÚBLICA (ISP-RJ). *BaseDPEvolucaoMensalCisp*. Disponível em: <https://www.ispdados.rj.gov.br/estatistica.html>.
