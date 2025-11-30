from datetime import date
import pandas as pd 
import streamlit as st 

st.title("Formulario para el usuario")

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
if 15 < edad < 18:
    mensaje = "Cumples el rango de edad para poder solicitar un permiso de conducir"
    formulario.write("mensaje")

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
    label="¿En qué delegación de la CDMX resides?",
    options=delegaciones,
    index=0)

confianza= formulario.slider(
    label="¿Qué tanto utilizas algún medio de transporte durante la semana?",
    min_value=0,
    max_value=7,
    value=5
)



redes=[
    "Sedan",
    "SUV",
    "Motocicleta",
    "Bicicleta",
    "Transporte Publico / Peaton",
]
#Botones tipo radio (solo puede selecionar una )
red_social=formulario.radio(
    label="¿En qué medio de transporte sueles viajar?",
    options=redes,
    index=3) #esto hace que haya una opcion predeterminada en este caso insta
    

accidentes=formulario.toggle("¿Tu vehiculo cuenta con seguro?")


formulario.write("Selecciona las casillas que cumplan con tu caso")

vacantes=formulario.checkbox("He usado el celular mientras manejo")
escolaridad=formulario.checkbox("Tengo conocidos que han sufrido de choques por imprudencias")
experiencia=formulario.checkbox("He manejado alcoholizado")
discriminación=formulario.checkbox("Me he saltado el alto de un semaforo")
choque=formulario.checkbox("He tenido un accidente vial")

fecha=formulario.date_input(
    label="Fecha en la que ocurrio el accidente vial",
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
    "Seguro":accidentes,
    "Vacantes":vacantes,
    "Escolaridad":escolaridad,
    "Experiencia":experiencia,
    "Discriminación":discriminación,
    "Choque":choque,
    "Fecha de Incidentes":fecha,
    "Compartir Datos":datos
    }])
    
    resultados_df=pd.concat([resultados_df,nueva_fila],
                        ignore_index=True)
    resultados_df.to_csv("datos/resultados.csv",
                     index=False)

    formulario.success("¡Registro Guardado!")


if guardar:
    if 15 < edad < 18:
        mensaje = """Cumples el rango de edad para poder solicitar un permiso de conducir 
        [Permiso de Menor de edad](https://semovi.cdmx.gob.mx/tramites-y-servicios/vehiculos-particulares/permiso-para-conducir-para-menores)"""
        st.warning(mensaje)
