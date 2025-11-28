import streamlit as st 

st.title("Crisis de Movilidad en la CDMX")

st.write("""

## PROBLEMÁTICA: Accidentes automovilísticos en las principales vías rápidas en zona urbana de la Ciudad de México.

### Introducción a la problematica:

	En la mayor parte del mundo, con respectivas excepciones, una de las mayores causas de mortalidad son los accidentes automovilísticos. Específicamente, es la octava causa de muerte con más víctimas en los últimos años (OMS, 2025). Sin embargo, de qué forma este fenómeno se comporta y representa un problema real y de carácter público para México. 
A nivel mundial, México en su conjunto ocupa el 9no lugar en accidentes de tránsito (OMS, 2025). Producto de las condiciones sobre las cuales se transita automovilisticamente en la Ciudad de México, contemplando factores como la planificación urbana, el estado de la infraestructura urbana, la cultura de manejo entre demás regulaciones y procedimientos de distintas índoles, se producen en mayor frecuencia los accidentes automovilísticos , afectando principalmente a los motociclistas y peatones.  
Ha de ser mencionado que la forma en que se lleva a cabo el mantenimiento de la vialidad en la CDMX depende de la Secretaría de Obras y Servicios de la Ciudad de México (SOBSE) , adicionalmente el estado mexicano otorga concesiones a empresas las cuales deben darle dicho mantenimiento (Aleática / OHL,Controladora Vía Rápida Poetas Y Grupo IDEAL).
Finalmente esta situación acaba materializando no tan solo en muertes y lesiones condicionantes, sino que en pérdidas económicas, tanto de fuerza laboral como de recursos materiales, empeoramiento progresivo y acumulativo de la vialidad, todo delante de situaciones de impunidad, corrupción, desigualdad e irregularidad.


### Variables
1. Variable 1:  Tipo de vehículo (Propensión a choque o ciertos tipos de)
2. SEGUNDO ELEMENTO
3. TERCER ELEMENTO

### LISTAS NO ORDENADAS
- PRIMER ELE
    - BLABLALBA
- SEGUNDO ELE
- TERCER ELE

### DECORACIONES DE TEXTO 
- TEXTO EN *CURSIVAS*
- TEXTO EN **NEGRITAS**
- TEXTO EN ***CURSIVAS Y NEGRITAS*** 

### COLORES EN TEXTO 
- TEXTO EN :blue[azul]
- texto con :red-background[fondo rojo]
- texto con :red-background[:blue[fondo rojo y texto en azul]]

### Enlaces a sitios externos 
- enlace directo : https://amfs.tec.mx/nidp/saml2/sso?id=itesmauth-identidadsl2&sid=0&option=credential&sid=0

- enlace sin texto : [curso tc1001b](https://amfs.tec.mx/nidp/saml2/sso?id=itesmauth-identidadsl2&sid=0&option=credential&sid=0)


### EMOJIS E ICONOS 
- EMOJI :confused:
- ICONOS :material/home:

### TABLAS 
| MATRICULAS | NOMBRE |
| ---- | ----|
| 179897879 | JUAN PREREZ |
| 678987678 | ANDRE PUCHARDO |
| 456789876 | PEDRO CONNOR |
 
### latex 
- en misma linea $\sum_{k=1}^{n}k^{2}-1$
- en su propia linea $$\sum_{k=1}^{n}k^{2}-1$$


""")

st.image("Imagenes/pexels-freestockpro-1031698.jpg")
st.caption("obtenida de:https://www.pexels.com/es-es/foto/foto-aerea-de-vehiculos-en-la-ciudad-1031698/")

c1 , c2 = st.columns(2)
c1.write("""GABUBUBUBUBUBUBUBUBUBUBUBUBUBUBUBUBU""")
c2.image("Imagenes/pexels-freestockpro-1031698.jpg")
c2.caption("https://www.pexels.com/es-es/foto/foto-aerea-de-vehiculos-en-la-ciudad-1031698/ ")
c3, c4 = st.columns ([0.3, 0.7])
c3. write("""In hac habitasse platea discmst. Nulla""")
c4.image("Imagenes/pexels-freestockpro-1031698.jpg")
c4.caption("https://www.pexels.com/es-es/foto/foto-aerea-de-vehiculos-en-la-ciudad-1031698/")

