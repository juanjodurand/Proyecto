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

trabajadores_df= cargar_datos_csv("Datos/sara_tabla.csv")

st.title("Estudios consultados")

st.dataframe(trabajadores_df)
st.caption("Tomada de ...")

st.bar_chart(trabajadores_df, x="Precio (P, $/sudadera)", y="Cantidad demandada (Q, sudaderas/semana)")

st.scatter_chart(trabajadores_df, x="Precio (P, $/sudadera)", y="Cantidad demandada (Q, sudaderas/semana)")

st.line_chart(trabajadores_df, x="Precio (P, $/sudadera)", y="Cantidad demandada (Q, sudaderas/semana)")

c1,c2,c3= st.columns(3)
c1.metric("aprobados",30, "6%")
c2.metric("arriba 90","10 alumnas", "-3%")
c3.metric("Promedio",85,2)