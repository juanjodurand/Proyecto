import pandas as pd
import streamlit as st

@st.cache_data
def cargar_datos_csv(nombre):
    df = pd.read_csv(nombre)
    return df

@st.cache_data
def cargar_datos_excel(nombre):
    df = pd.read_excel(nombre)
    return df

trabajadores_df = cargar_datos_csv("datos/tabla.csv")

st.title("Estudios consultados")

st.dataframe(trabajadores_df)
st.caption("Estudios consultados")