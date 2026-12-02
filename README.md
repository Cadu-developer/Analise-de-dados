
# 📊 Portfólio de Análise de Dados — Brasil (Streamlit + Python)

Repositório com dashboards interativos desenvolvidos em **Python**, **Pandas**, **Plotly** e **Streamlit** para exploração de indicadores socioeconómicos, geográficos e ambientais dos estados brasileiros (2012 vs. 2026).

---

## 📁 Projetos Incluídos

### 1. 💼 Trabalho e População Desocupada (`Analise-Desemprego-Brasil`)
* **Objetivo:** Comparar a distribuição percentual de homens e mulheres entre a população desocupada nos 27 estados (1º trimestre de 2012 vs. 2026).
* **Destaques:** Gráficos de barras agrupadas e empilhadas, cálculo de variação em pontos percentuais (p.p.) e notas metodológicas sobre a PNAD Contínua.
* **Caminho do ficheiro principal:** `Analise-Desemprego-Brasil/stream/app.py`

### 2. 🌳🔥 Desmatamento e Focos de Incêndio (`Analise-Desmatamento-e-Queimadas-Brasil`)
* **Objetivo:** Analisar a evolução da supressão vegetal (km²) e dos focos de calor por estado, região e bioma predominante (Amazônia, Cerrado, Caatinga, Mata Atlântica, Pantanal e Pampa).
* **Destaques:** Filtros combinados por região e bioma, comparação temporal 2012–2026 e ranking automático de redução/aumento por UF.
* **Caminho do ficheiro principal:** `Analise-Desmatamento-e-Queimadas-Brasil/stream/app.py`

### 3. 🗺️ Indicadores Sociais e Geográficos (`Analise_Social_Geografica_Brasil`)
* **Objetivo:** Cruzar variáveis territoriais (área, densidade demográfica e coordenadas das capitais) com indicadores de desenvolvimento (IDH, PIB per capita, internet, alfabetização e saneamento).
* **Destaques:** Mapa interativo (`scatter_mapbox`) proporcional à população, KPIs dinâmicos e tabela comparativa de evolução estadual.
* **Caminho do ficheiro principal:** `Analise_Social_Geografica_Brasil/stream/app.py`

---

## 🚀 Como Executar Localmente

1. Entre na pasta `stream` do projeto desejado:
   ```bash
   cd Analise-Desemprego-Brasil/stream
