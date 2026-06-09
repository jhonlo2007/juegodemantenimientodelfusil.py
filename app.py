import streamlit as st
import pandas as pd
from datetime import date

st.set_page_config(
    page_title="Control de Mantenimiento Preventivo",
    page_icon="🛡️",
    layout="wide"
)

st.title("🛡️ Sistema de Control de Mantenimiento Preventivo")
st.subheader("Registro e inspección de fusiles")

# Cargar datos
try:
    df = pd.read_csv("datos.csv")
except:
    df = pd.DataFrame(columns=[
        "Código",
        "Modelo",
        "Responsable",
        "Fecha",
        "Estado",
        "Observaciones"
    ])

st.sidebar.header("Nuevo Registro")

codigo = st.sidebar.text_input("Código")
modelo = st.sidebar.text_input("Modelo")
responsable = st.sidebar.text_input("Responsable")
fecha = st.sidebar.date_input("Fecha", date.today())

estado = st.sidebar.selectbox(
    "Estado",
    ["Operativo", "Requiere Inspección", "En Mantenimiento"]
)

observaciones = st.sidebar.text_area("Observaciones")

if st.sidebar.button("Guardar"):
    nuevo = pd.DataFrame([{
        "Código": codigo,
        "Modelo": modelo,
        "Responsable": responsable,
        "Fecha": fecha,
        "Estado": estado,
        "Observaciones": observaciones
    }])

    df = pd.concat([df, nuevo], ignore_index=True)
    df.to_csv("datos.csv", index=False)
    st.sidebar.success("Registro guardado")

st.header("Registros")

st.dataframe(df, use_container_width=True)

st.header("Estadísticas")

if not df.empty:
    st.bar_chart(df["Estado"].value_counts())
else:
    st.info("No existen registros.")
