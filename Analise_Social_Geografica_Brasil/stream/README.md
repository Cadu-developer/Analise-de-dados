# Dashboard — Indicadores Sociais e Geográficos do Brasil

## Como executar

1. Abra a pasta `stream` no VS Code ou terminal.
2. Instale as dependências e execute o Streamlit:

```bash
pip install -r requirements.txt
streamlit run app.py
```

## O que o dashboard mostra

- Filtro dinâmico por **Região**, **UF**, **Indicador Social/Geográfico** e **Ano (2012 vs. 2026)**.
- **KPIs territoriais e demográficos** (`st.metric`): UFs selecionadas, população total, área em km² e média do indicador.
- **Gráfico de barras agrupadas**: comparação direta entre 2012 e 2026 por estado.
- **Mapa interativo (`px.scatter_mapbox`)**: localização das capitais (latitude/longitude) com tamanho proporcional à população e cor pelo indicador social.
- **Tabela de variação**: cálculo automático da evolução entre 2012 e 2026 por estado.
