import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

PASTA = Path(__file__).resolve().parent  # planilhas ficam ao lado do app.py

st.set_page_config(page_title="Desmatamento e Incêndios nos Biomas", layout="wide")
st.title("🌳🔥 Desmatamento e Focos de Incêndio nos Biomas")
st.write("Comparação entre 2012 e 2026, por estado (UF), região e bioma predominante.")


@st.cache_data
def carregar_dados():
    df_2012 = pd.read_excel(PASTA / "Tabela_desmatamento_incendio_2012.xlsx", engine="calamine")
    df_2026 = pd.read_excel(PASTA / "Tabela_desmatamento_incendio_2026.xlsx", engine="calamine")

    # As colunas 6 e 7 apresentam a área desmatada (km²) e os focos de incêndio.
    for df, ano in [(df_2012, 2012), (df_2026, 2026)]:
        df.columns = ["UF", "Código", "Estado", "Região", "Bioma", "Desmatamento (km²)", "Focos de Incêndio"]
        df["Ano"] = ano

    return pd.concat([df_2012, df_2026], ignore_index=True)


dados = carregar_dados()

st.sidebar.header("Filtros")
regiao = st.sidebar.selectbox("Região", ["Todas"] + sorted(dados["Região"].unique().tolist()))
bioma = st.sidebar.selectbox("Bioma predominante", ["Todos"] + sorted(dados["Bioma"].unique().tolist()))

ufs_filtradas = dados.copy()
if regiao != "Todas":
    ufs_filtradas = ufs_filtradas[ufs_filtradas["Região"] == regiao]
if bioma != "Todos":
    ufs_filtradas = ufs_filtradas[ufs_filtradas["Bioma"] == bioma]

uf = st.sidebar.selectbox("UF", ["Todas"] + sorted(ufs_filtradas["UF"].unique().tolist()))
indicador = st.sidebar.selectbox("Indicador ambiental", ["Desmatamento (km²)", "Focos de Incêndio"])
ano_grafico = st.sidebar.selectbox("Ano para o 2º gráfico", [2012, 2026], index=1)
st.sidebar.selectbox("Causa do incêndio", ["Sem dados"], disabled=True)
st.sidebar.selectbox("Tipo de vegetação secundária", ["Sem dados"], disabled=True)
st.sidebar.caption("As planilhas não detalham a causa específica da ignição nem a vegetação secundária.")

filtrado = ufs_filtradas if uf == "Todas" else ufs_filtradas[ufs_filtradas["UF"] == uf]

st.info(
    "Atenção: os valores mostram a **área total de supressão vegetal (km²)** e o **número acumulado de focos "
    "de calor detectados por satélite (INPE)** por estado e bioma predominante."
)

col1, col2, col3 = st.columns(3)
col1.metric("UFs selecionadas", filtrado["UF"].nunique())
col2.metric("Biomas abrangidos", filtrado["Bioma"].nunique())
col3.metric("Anos comparados", "2012 e 2026")

# Gráfico 1: comparação do indicador escolhido entre 2012 e 2026 por UF.
st.subheader(f"1. Comparação entre 2012 e 2026 — {indicador}")
fig1 = px.bar(
    filtrado.assign(Ano=filtrado["Ano"].astype(str)),
    x="UF",
    y=indicador,
    color="Ano",
    barmode="group",
    color_discrete_sequence=["#2d6a4f", "#d97706"],
    labels={indicador: indicador, "UF": "Estado", "Ano": "Ano"},
    hover_data=["Estado", "Região", "Bioma"],
)
st.plotly_chart(fig1, width="stretch")

# Gráfico 2: distribuição por Bioma e Região no ano escolhido.
st.subheader(f"2. Distribuição de {indicador} por Bioma e Região — {ano_grafico}")
so_ano = filtrado[filtrado["Ano"] == ano_grafico]
fig2 = px.bar(
    so_ano,
    x="Bioma",
    y=indicador,
    color="Região",
    barmode="stack",
    labels={indicador: indicador, "Bioma": "Bioma Predominante", "Região": "Região"},
    hover_data=["Estado", "UF"],
    color_discrete_sequence=["#1b4332", "#40916c", "#f59e0b", "#e76f51", "#3b82f6"],
)
st.plotly_chart(fig2, width="stretch")

# Tabela de diferenças: variação absoluta e percentual entre 2012 e 2026.
a = filtrado[filtrado["Ano"] == 2012][["UF", "Estado", "Região", "Bioma", "Desmatamento (km²)", "Focos de Incêndio"]]
b = filtrado[filtrado["Ano"] == 2026][["UF", "Desmatamento (km²)", "Focos de Incêndio"]]
comparacao = a.merge(b, on="UF", suffixes=(" 2012", " 2026"))
comparacao["Variação Desmatamento (km²)"] = comparacao["Desmatamento (km²) 2026"] - comparacao["Desmatamento (km²) 2012"]
comparacao["Variação Focos"] = comparacao["Focos de Incêndio 2026"] - comparacao["Focos de Incêndio 2012"]

st.subheader("3. Tabela comparativa por Estado e Bioma")
st.dataframe(comparacao, width="stretch", hide_index=True)

if not comparacao.empty:
    maior_queda_desmat = comparacao.loc[comparacao["Variação Desmatamento (km²)"].idxmin()]
    maior_alta_focos = comparacao.loc[comparacao["Variação Focos"].idxmax()]
    st.write(
        f"**Maior redução no desmatamento:** "
        f"{maior_queda_desmat['Estado']} ({maior_queda_desmat['Variação Desmatamento (km²)']:+,.0f} km²).  "
        f"**Maior aumento nos focos de incêndio:** "
        f"{maior_alta_focos['Estado']} ({maior_alta_focos['Variação Focos']:+,.0f} focos)."
    )

st.warning(
    "Não é possível determinar a proporção exata de incêndios criminosos vs. causas naturais, "
    "nem mapear áreas embargadas por propriedade privada: essas informações não aparecem nas planilhas enviadas."
)

st.subheader("📰 Notícias e dados oficiais sobre biomas")
st.markdown(
    "- **MapBiomas Alerta (RAD 2025/2026):** "
    "[Desmatamento no Brasil fica abaixo de 1 milhão de hectares pela primeira vez na série histórica](https://brasil.mapbiomas.org/desmatamento-no-brasil-fica-abaixo-de-1-milhao-de-hectares-em-2025/).\n"
    "- **Programa Queimadas — INPE (Novembro de 2026):** "
    "[Monitoramento de focos ativos por bioma e estado no BDQueimadas](https://data.inpe.br/queimadas/situacao_atual/)."
)

st.subheader("📷 Biomas brasileiros")
c1, c2, c3, c4, c5, c6 = st.columns(6)
with c1:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock493168426-cke.jpg",
        caption="Floresta Amazônica.",
        width="stretch",
    )
with c2:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock2046776318-cke.jpg",
        caption="Cerrado.",
        width="stretch",
    )
    
with c3:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock1234729855-cke.jpg",
        caption="Caatinga.",
        width="stretch",
    )
    
with c4:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock2001158093-cke.jpg",
        caption="Mata Atlântica.",
        width="stretch",
    )
    
with c5:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock1520274866-cke.jpg",
        caption="Pantanal.",
        width="stretch",
    )
    
with c6:
    st.image(
        "https://static.todamateria.com.br/upload/sh/ut/shutterstock1768719257-cke.jpg",
        caption="Pampa.",
        width="stretch",
    )
st.caption("As fotos são carregadas da internet (Toda Matéria).")
