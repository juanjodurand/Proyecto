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

datos= cargar_datos_csv("Datos/semovi.csv")

st.write(datos.columns)

st.title("Estudios consultados")

st.dataframe(datos)
st.caption("Tomada de ...")

st.bar_chart(datos, x="AÑOS", y="REPORTES")

st.bar_chart(datos,x="AÑOS", y="AFECTADOS")

st.bar_chart(datos,x="AÑOS", y="LESIONADOS")

st.bar_chart(datos,x="AÑOS", y="FALLECIDOS")
