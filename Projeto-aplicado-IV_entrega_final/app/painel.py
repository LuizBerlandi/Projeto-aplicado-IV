"""Painel analítico — Criminalidade no estado do Rio de Janeiro (ISP-RJ).

Execute o notebook antes (ele gera a pasta outputs/) e depois:
    streamlit run app/painel.py
"""
from pathlib import Path
import pandas as pd
import streamlit as st
from statsmodels.tsa.seasonal import STL

RAIZ = Path(__file__).resolve().parents[1]
OUT = RAIZ / "outputs"
NOMES = {"letalidade_violenta": "Letalidade violenta", "hom_doloso": "Homicídio doloso",
         "total_roubos": "Total de roubos", "total_furtos": "Total de furtos"}

st.set_page_config(page_title="Criminalidade RJ — séries temporais", layout="wide")
st.title("Criminalidade no estado do Rio de Janeiro — painel de séries temporais")
st.caption("Fonte: ISP-RJ, BaseDPEvolucaoMensalCisp. Projeto Aplicado IV — Mackenzie.")

if not (OUT / "series_estado.csv").exists():
    st.error("Pasta outputs/ não encontrada. Execute o notebook do projeto primeiro.")
    st.stop()

estado = pd.read_csv(OUT / "series_estado.csv", parse_dates=["data"], index_col="data")
regional = pd.read_csv(OUT / "series_regionais.csv", parse_dates=["data"])

c1, c2 = st.columns(2)
ind = c1.selectbox("Indicador", list(NOMES), format_func=NOMES.get)
regioes = ["Estado (total)"] + sorted(regional["regiao"].unique())
reg = c2.selectbox("Recorte territorial", regioes)

serie = estado[ind] if reg == "Estado (total)" else \
    regional[regional.regiao == reg].set_index("data")[ind].asfreq("MS")

anos_completos = serie.groupby(serie.index.year).size() == 12
anual = serie.groupby(serie.index.year).sum()[anos_completos]
k1, k2, k3 = st.columns(3)
k1.metric("Último mês", f"{serie.iloc[-1]:,.0f}", f"{serie.index[-1]:%m/%Y}", delta_color="off")
k2.metric("Últimos 12 meses", f"{serie.iloc[-12:].sum():,.0f}",
          f"{(serie.iloc[-12:].sum() / serie.iloc[-24:-12].sum() - 1) * 100:+.1f}% vs 12 meses anteriores",
          delta_color="inverse")
k3.metric(f"Último ano completo ({anual.index[-1]})", f"{anual.iloc[-1]:,.0f}",
          f"{(anual.iloc[-1] / anual.iloc[0] - 1) * 100:+.1f}% vs {anual.index[0]}", delta_color="inverse")

st.subheader("Série mensal e média móvel de 12 meses")
st.line_chart(pd.DataFrame({"mensal": serie, "média móvel 12m": serie.rolling(12).mean()}))

st.subheader("Decomposição STL")
r = STL(serie, period=12, robust=True).fit()
a, b = st.columns(2)
a.line_chart(pd.DataFrame({"tendência": r.trend}))
b.line_chart(pd.DataFrame({"sazonalidade": r.seasonal}))

if reg == "Estado (total)":
    rup = OUT / "rupturas_segmentos.csv"
    if rup.exists():
        st.subheader("Regimes identificados (pontos de ruptura)")
        t = pd.read_csv(rup)
        st.dataframe(t[t.Indicador == NOMES[ind]], hide_index=True, width="stretch")

st.subheader("Desempenho dos modelos (MAPE médio, validação em origem móvel 5 × 12 meses)")
f = OUT / "mape_origem_movel_series.csv"
if f.exists():
    st.dataframe(pd.read_csv(f, index_col=0).round(2), width="stretch")

if ind == "letalidade_violenta" and reg == "Estado (total)":
    st.subheader("Projeção para os próximos 12 meses")
    p = pd.read_csv(OUT / "projecao_letalidade_12m.csv", index_col=0)
    p.index = pd.to_datetime(p.index, format="%m/%Y")
    hist = serie.loc[serie.index >= serie.index[-36]].rename("observado")
    st.line_chart(pd.concat([hist, p.rename(columns={"previsão": "projeção"})], axis=1))
    st.dataframe(p.assign(mes=p.index.strftime("%m/%Y")).set_index("mes"), width="stretch")
