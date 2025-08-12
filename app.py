
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Controle Financeiro", layout="centered")

st.title("💰 Controle Financeiro - Uber")

# Armazenamento em sessão
if "dados" not in st.session_state:
    st.session_state["dados"] = pd.DataFrame(columns=["Tipo", "Valor"])

# Entradas
tipo = st.selectbox("Tipo de Registro", ["Ganho", "Gasto"])
valor = st.number_input("Valor (R$)", min_value=0.0, step=1.0)
if st.button("Adicionar"):
    st.session_state["dados"] = pd.concat([st.session_state["dados"], pd.DataFrame({"Tipo": [tipo], "Valor": [valor]})], ignore_index=True)

# Meta diária
meta = st.number_input("Meta diária (R$)", min_value=0.0, step=10.0)
total_ganhos = st.session_state["dados"].query("Tipo == 'Ganho'")["Valor"].sum()
falta_meta = meta - total_ganhos

# Exibir tabela
st.subheader("📋 Registros")
st.dataframe(st.session_state["dados"])

# Exibir gráfico
if not st.session_state["dados"].empty:
    fig = px.bar(st.session_state["dados"], x="Tipo", y="Valor", color="Tipo", color_discrete_map={"Ganho": "green", "Gasto": "red"})
    st.plotly_chart(fig)

# Meta
st.subheader("🎯 Status da Meta")
if falta_meta > 0:
    st.warning(f"Faltam R$ {falta_meta:.2f} para bater a meta!")
else:
    st.success("Meta diária atingida! 🎉")
