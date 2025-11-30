import streamlit as st 

st.title("Seguridad en las calles: Choques en la Ciudad de México")

st.write("""

## **PROBLEMÁTICA: Accidentes automovilísticos en las principales vías rápidas en zona urbana de la Ciudad de México.**

### **Introducción a la problematica:**

	En la mayor parte del mundo, con respectivas excepciones, una de las mayores causas de mortalidad son los accidentes automovilísticos. Específicamente, es la octava causa de muerte con más víctimas en los últimos años (OMS, 2025). Sin embargo, de qué forma este fenómeno se comporta y representa un problema real y de carácter público para México. 
A nivel mundial, México en su conjunto ocupa el 9no lugar en accidentes de tránsito (OMS, 2025). Producto de las condiciones sobre las cuales se transita automovilisticamente en la Ciudad de México, contemplando factores como la planificación urbana, el estado de la infraestructura urbana, la cultura de manejo entre demás regulaciones y procedimientos de distintas índoles, se producen en mayor frecuencia los accidentes automovilísticos , afectando principalmente a los motociclistas y peatones.  
Ha de ser mencionado que la forma en que se lleva a cabo el mantenimiento de la vialidad en la CDMX depende de la Secretaría de Obras y Servicios de la Ciudad de México (SOBSE) , adicionalmente el estado mexicano otorga concesiones a empresas las cuales deben darle dicho mantenimiento (Aleática / OHL,Controladora Vía Rápida Poetas Y Grupo IDEAL).
Finalmente esta situación acaba materializando no tan solo en muertes y lesiones condicionantes, sino que en pérdidas económicas, tanto de fuerza laboral como de recursos materiales, empeoramiento progresivo y acumulativo de la vialidad, todo delante de situaciones de impunidad, corrupción, desigualdad e irregularidad.


### **Variables**
1. Tipo de vehículo 
	- (Propensión a choque o ciertos tipos de vehiculos)
2. Hora 
	- (Fluctuaciones viales con respecto a horas de tráfico)
3. Estado del conductor 
	- (Sobrio, ebrio, fatigado, distraído) 
4. Tipo de Accidente 
	- (Choque, Derrape, Atropellamiento, Caída de ciclista Volcadura, Caída de pasajero)
5. Género del conductor 
	- ( Femenino / Masculino)


### **Enlaces a sitios externos**

- [Reportes Trimestrales de Hechos de Tránsito](https://semovi.cdmx.gob.mx/tramites-y-servicios/transparencia/reportes-e-informes/hechos-de-transito)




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



