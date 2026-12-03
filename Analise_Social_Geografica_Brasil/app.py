import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

PASTA = Path(__file__).resolve().parent  # planilhas ficam ao lado do app.py

st.set_page_config(page_title="Indicadores Sociais e Geográficos — Brasil", layout="wide")
st.title("🗺️ Indicadores Sociais e Geográficos do Brasil")
st.write("Comparação socioeconômica e espacial entre 2012 e 2026, por estado (UF) e macrorregião.")


@st.cache_data
def carregar_dados():
    df_2012 = pd.read_excel(PASTA / "Tabela_Social_Geografica_2012.xlsx", engine="calamine")
    df_2026 = pd.read_excel(PASTA / "Tabela_Social_Geografica_2026.xlsx", engine="calamine")

    df_2012["Ano"] = 2012
    df_2026["Ano"] = 2026

    return pd.concat([df_2012, df_2026], ignore_index=True)


dados = carregar_dados()

# Sidebar de filtros (inspirada no layout original)
st.sidebar.header("Filtros")
regiao = st.sidebar.selectbox("Região", ["Todas"] + sorted(dados["Região"].unique().tolist()))

ufs_disponiveis = (
    sorted(dados["Sigla"].unique().tolist())
    if regiao == "Todas"
    else sorted(dados[dados["Região"] == regiao]["Sigla"].unique().tolist())
)
uf = st.sidebar.selectbox("UF", ["Todas"] + ufs_disponiveis)

indicadores = [
    "IDH",
    "Acesso à Internet (%)",
    "Alfabetização (%)",
    "Saneamento Básico (%)",
    "PIB per Capita (R$)",
    "Densidade (hab/km²)",
]
indicador = st.sidebar.selectbox("Indicador Social / Geográfico", indicadores, index=0)
ano_mapa = st.sidebar.selectbox("Ano para o Mapa e Composição", [2012, 2026], index=1)

# Aplicar filtros
filtrado = dados.copy()
if regiao != "Todas":
    filtrado = filtrado[filtrado["Região"] == regiao]
if uf != "Todas":
    filtrado = filtrado[filtrado["Sigla"] == uf]

st.info(
    "Atenção: este painel integra variáveis **geográficas** (área, densidade demográfica e coordenadas das capitais) "
    "com **indicadores sociais** (IDH, internet, alfabetização, saneamento e PIB per capita) em 2012 e 2026."
)

# KPIs principais (estilo st.columns + st.metric)
so_ano_atual = filtrado[filtrado["Ano"] == ano_mapa]
col1, col2, col3, col4 = st.columns(4)
col1.metric("UFs selecionadas", so_ano_atual["Sigla"].nunique())
col2.metric(f"População Total ({ano_mapa})", f"{so_ano_atual['População'].sum():,.0f}".replace(",", "."))
col3.metric(f"Área Total (km²)", f"{so_ano_atual['Área (km²)'].sum():,.0f}".replace(",", "."))
col4.metric(
    f"Média — {indicador}",
    f"{so_ano_atual[indicador].mean():.3f}" if indicador == "IDH" else f"{so_ano_atual[indicador].mean():,.1f}",
)

# Gráfico 1: Comparação do indicador escolhido entre 2012 e 2026 por UF
st.subheader(f"1. Evolução entre 2012 e 2026 — {indicador}")
fig1 = px.bar(
    filtrado.assign(Ano=filtrado["Ano"].astype(str)),
    x="Sigla",
    y=indicador,
    color="Ano",
    barmode="group",
    color_discrete_sequence=["#377db4", "#f59e0b"],
    labels={"Sigla": "Estado (UF)", "Ano": "Ano"},
    hover_data=["Estado", "Região", "Capital"],
)
st.plotly_chart(fig1, width="stretch")

# Gráfico 2 e Mapa Geográfico lado a lado
col_esq, col_dir = st.columns([1.15, 1])

with col_esq:
    st.subheader(f"2. Distribuição Espacial ({ano_mapa}) — {indicador}")
    fig_mapa = px.scatter_map(
        so_ano_atual,
        lat="Latitude",
        lon="Longitude",
        size="População",
        color=indicador,
        hover_name="Estado",
        hover_data={
            "Capital": True,
            "Região": True,
            "Área (km²)": ":,.0f",
            "Densidade (hab/km²)": ":.1f",
            "Latitude": False,
            "Longitude": False,
        },
        color_continuous_scale="Viridis",
        size_max=34,
        zoom=3.2,
        center={"lat": -14.235, "lon": -51.925},
        map_style="carto-positron",
    )
    fig_mapa.update_layout(margin={"r": 0, "t": 0, "l": 0, "b": 0}, height=430)
    st.plotly_chart(fig_mapa, width="stretch")

with col_dir:
    st.subheader(f"3. Perfil de Infraestrutura Social ({ano_mapa})")
    fig2 = px.bar(
        so_ano_atual,
        x="Sigla",
        y=["Acesso à Internet (%)", "Alfabetização (%)", "Saneamento Básico (%)"],
        barmode="group",
        labels={"value": "Percentual (%)", "variable": "Indicador", "Sigla": "Estado (UF)"},
        color_discrete_sequence=["#377db4", "#10b981", "#e879a5"],
    )
    fig2.update_layout(yaxis_range=[0, 105], height=430)
    st.plotly_chart(fig2, width="stretch")

# Tabela comparativa de variações entre 2012 e 2026 (inspirada na seção 3 do código original)
a = filtrado[filtrado["Ano"] == 2012][["Sigla", "Estado", "Região", "Área (km²)", indicador]].rename(
    columns={indicador: f"{indicador} (2012)"}
)
b = filtrado[filtrado["Ano"] == 2026][["Sigla", indicador]].rename(columns={indicador: f"{indicador} (2026)"})
dens = filtrado[filtrado["Ano"] == 2026][["Sigla"]].assign(
    **{"Densidade 2026 (hab/km²)": filtrado[filtrado["Ano"] == 2026]["Densidade (hab/km²)"]}
)
comparacao = a.merge(b, on="Sigla").merge(dens, on="Sigla")
comparacao["Variação (2012 → 2026)"] = comparacao[f"{indicador} (2026)"] - comparacao[f"{indicador} (2012)"]

st.subheader("4. Tabela Comparativa e Variação Territorial")
st.dataframe(comparacao.round(3 if indicador == "IDH" else 2), width="stretch", hide_index=True)

if not comparacao.empty:
    maior_alta = comparacao.loc[comparacao["Variação (2012 → 2026)"].idxmax()]
    formato = "+.3f" if indicador == "IDH" else "+.1f"
    st.write(
        f"**Maior avanço em {indicador}:** "
        f"{maior_alta['Estado']} ({maior_alta['Variação (2012 → 2026)']:{formato}})."
    )

st.subheader("📚 Fontes e Metodologia")
st.markdown(
    "- **IBGE — Censo Demográfico & PNAD Contínua:** População residente, área territorial, densidade demográfica e acesso à internet.\n"
    "- **Atlas do Desenvolvimento Humano no Brasil (PNUD / Ipea / FJP):** Índice de Desenvolvimento Humano Municipal/Estadual (IDHM/IDH).\n"
    "- **Sistema Nacional de Informações sobre Saneamento (SNIS):** Cobertura de abastecimento e esgotamento sanitário."
)
