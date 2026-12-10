# German Inequality and Social Cohesion

## Project overview

Distribution of German economic and social gains, 1990–2017.

## Research or development question

How inclusive was economic growth across regions and genders?

## Objectives and proposed methodology

Compare historical inequality and social indicators; reconcile overlap with related German studies.

## Data and evidence

Source versions, access conditions, variable definitions and provenance must be recorded before analytical claims are made.

## Repository structure

The local laboratory baseline reserves `data/`, `src/`, `notebooks/`, `scripts/`, `tests/`, `docs/` and `reports/`. Existing project-specific directories may coexist. Empty directories may not appear in Git.

## Reproducibility and limitations

Execution instructions, dependencies, data availability and validation results require confirmation against the selected code revision. No new results or verified execution are claimed by this documentation update.

## Project status

Documented project scope — implementation and reproducibility not independently verified in this editorial pass.

## Licensing

Consult the applicable repository license and third-party data terms; this README grants no additional rights.

---

## Historical project documentation

The following material reproduces the previously published README in its original language. It records historical project descriptions, methods, reported results and execution instructions, not a new validation. Where it conflicts with the current overview, the discrepancy remains open for project-level review. Historical claims, links, commands and dependencies have not been independently verified.

# Projeto: Desigualdade e Coesão Social – Alemanha (1990–2017)

## 📌 Sobre o Projeto
Este estudo analisa a desigualdade e a coesão social na Alemanha entre 1990 e 2017, explorando se o crescimento econômico foi inclusivo e como se distribuíram os benefícios sociais entre regiões e gêneros.

O estudo complementa o trabalho ambiental, oferecendo uma visão mais completa do desenvolvimento alemão em múltiplas dimensões.

---

## 🎯 Objetivos
1. Avaliar se o crescimento econômico beneficiou toda a população.
2. Identificar disparidades regionais (Leste x Oeste) e de gênero.
3. Relacionar indicadores sociais com PIB per capita.
4. Organizar dados e visualizações de forma clara e reprodutível.

---

## 📂 Estrutura do Diretório
```text
README.md
dados_desigualdade_alemanha.csv
grafico_gini_vs_pib.png
grafico_pobreza_vs_pib.png
grafico_desemprego_longoprazo.png
```
> Observação: novos arquivos de dados e gráficos podem ser adicionados conforme avançam as análises.

---

## 📊 Indicadores Utilizados
- Índice de Gini (desigualdade de renda)
- Taxa de pobreza relativa (% da população)
- Desemprego de longo prazo (% da força de trabalho)
- Participação no mercado de trabalho por gênero
- Distribuição de renda regional (Leste vs Oeste)

---

## 💻 Scripts
Os scripts Python serão estruturados para:
1. Baixar e organizar os dados (via API do Banco Mundial ou CSVs oficiais)
2. Limpar e transformar os datasets
3. Gerar gráficos de tendências e comparações regionais
4. Salvar resultados em arquivos PNG e CSV

---

## 📈 Próximos Passos
1. Criar gráficos de séries temporais para todos os indicadores.
2. Comparar desigualdade com o crescimento do PIB per capita.
3. Mapear disparidades regionais e de gênero.
4. Elaborar insights estratégicos e possíveis recomendações de políticas públicas.

---

## 📝 Observações Finais
Este projeto visa fornecer uma análise detalhada da desigualdade e coesão social na Alemanha, integrando dados econômicos e sociais para entender se o crescimento econômico foi sustentável também do ponto de vista humano.
