# 📊 Portfólio de Análise de Dados — Brasil

Dashboards interativos feitos com **Python**, **Pandas**, **Plotly** e **Streamlit** para explorar indicadores dos estados brasileiros (2012 vs. 2026).

---

## 📁 Projetos e Links

### 1. 💼 Trabalho e População Desocupada
- **Acessar Dashboard:** [Clique aqui](https://bgmsthyh3ghtoqpjqwttsu.streamlit.app/)
- **Sobre:** Compara a distribuição de homens e mulheres na população desocupada nos 27 estados (2012 vs. 2026).
- **Arquivo:** `Analise-Desemprego-Brasil/stream/app.py`

### 2. 🌳🔥 Desmatamento e Focos de Incêndio
- **Acessar Dashboard:** [Clique aqui](https://2c5xqqteymg6jglagtfhsa.streamlit.app/)
- **Sobre:** Mostra a evolução do desmatamento (km²) e das queimadas por estado, região e bioma.
- **Arquivo:** `Analise-Desmatamento-e-Queimadas-Brasil/stream/app.py`

### 3. 🗺️ Indicadores Sociais e Geográficos
- **Acessar Dashboard:** [Clique aqui](https://ms6dsafwae4gorznahjied.streamlit.app)
- **Sobre:** Cruza dados territoriais com indicadores de desenvolvimento (IDH, PIB per capita, internet, alfabetização e saneamento).
- **Arquivo:** `Analise_Social_Geografica_Brasil/stream/app.py`

---

## 🚀 Como rodar localmente

```bash
# 1. Entre na pasta do projeto
cd Analise-Desemprego-Brasil/stream/

# 2. Instale as bibliotecas
pip install streamlit pandas plotly

# 3. Inicie o app
streamlit run app.py
