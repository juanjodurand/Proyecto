from datetime import date
import pandas as pd 
import streamlit as st 

st.title("Instrumento de medición")

formulario=st.form("formulario")


#Evitar lo más posible las preguntas abiertas 
#No preguntar el nombre

nombre=formulario.text_input( 
    label="Nombre",
    placeholder="ESCRIBA AQUI...",)

edad = formulario.number_input(
    label="Edad",
    min_value=0,
    max_value=130,
    value=18)

confianza= formulario.slider(
    label="Nivel de Confianza",
    min_value=1,
    max_value=10,
    value=5
)



redes=[
    "TikTok",
    "X",
    "Instagram",
    "Facebook",
]
#Botones tipo radio (solo puede selecionar una )
red_social=formulario.radio(
    label="Red social donde vio el deepfake",
    options=redes,
    index=3) #esto hace que haya una opcion predeterminada en este caso insta
    


#Botones checkbox (escoger varios)
delegaciones = [
    "Álvaro Obregón",
    "Azcapotzalco",
    "Benito Juárez",
    "Coyoacán",
    "Cuajimalpa de Morelos",
    "Cuauhtémoc",
    "Gustavo A. Madero",
    "Iztacalco",
    "Iztapalapa",
    "La Magdalena Contreras",
    "Miguel Hidalgo",
    "Milpa Alta",
    "Tláhuac",
    "Tlalpan",
    "Venustiano Carranza",
    "Xochimilco",
]

delegaciones=formulario.selectbox(
    label="Delegaciones",
    options=delegaciones,
    index=0)



formulario.write("Razones de desempleo")

vacantes=formulario.checkbox("No hay vacantes")
escolaridad=formulario.checkbox("Nivel de estudios")
experiencia=formulario.checkbox("Falta de experiencia")
discriminación=formulario.checkbox("Discriminación")

fecha=formulario.date_input(
    label="Fecha en la que ocurrio el incidente",
    min_value="1990-01-01",
    max_value="2030-12-31",
    value=date.today()
)

datos=formulario.toggle("¿Compartir tus datos?")

guardar=formulario.form_submit_button("Guardar")

if guardar:
    resultados_df=pd.read_csv("datos/resultados.csv")
    nueva_fila= pd.DataFrame([{
    "Nombre": nombre,
    "Edad":edad,
    "Nivel de confianza":confianza,
    "Red Social":red_social,
    "Delegaciónes":delegaciones,
    "Vacantes":vacantes,
    "Escolaridad":escolaridad,
    "Experiencia":experiencia,
    "Discriminación":discriminación,
    "Fecha de Incidentes":fecha,
    "Compartir Datos":datos
    }])
    
    resultados_df=pd.concat([resultados_df,nueva_fila],
                        ignore_index=True)
    resultados_df.to_csv("datos/resultados.csv",
                     index=False)

    formulario.success("¡Registro Guardado!")