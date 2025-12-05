import streamlit as st 

st.title("Seguridad en las calles: Choques en la Ciudad de México")


st.write("""

## **PROBLEMÁTICA: Accidentes automovilísticos en las principales vías rápidas en zona urbana de la Ciudad de México.**

### **Introducción a la problematica:**

En la mayor parte del mundo, con respectivas excepciones, una de las mayores causas de mortalidad son los accidentes automovilísticos. Específicamente, es la octava causa de muerte con más víctimas en los últimos años (OMS, 2025). Sin embargo, de qué forma este fenómeno se comporta y representa un problema real y de carácter público para México. 
A nivel mundial, México en su conjunto ocupa el 9no lugar en accidentes de tránsito (OMS, 2025). Producto de las condiciones sobre las cuales se transita automovilisticamente en la Ciudad de México, contemplando factores como la planificación urbana, el estado de la infraestructura urbana, la cultura de manejo entre demás regulaciones y procedimientos de distintas índoles, se producen en mayor frecuencia los accidentes automovilísticos , afectando principalmente a los motociclistas y peatones.  
Ha de ser mencionado que la forma en que se lleva a cabo el mantenimiento de la vialidad en la CDMX depende de la Secretaría de Obras y Servicios de la Ciudad de México (SOBSE) , adicionalmente el estado mexicano otorga concesiones a empresas las cuales deben darle dicho mantenimiento (Aleática / OHL,Controladora Vía Rápida Poetas Y Grupo IDEAL).
Finalmente esta situación acaba materializando no tan solo en muertes y lesiones condicionantes, sino que en pérdidas económicas, tanto de fuerza laboral como de recursos materiales, empeoramiento progresivo y acumulativo de la vialidad, todo delante de situaciones de impunidad, corrupción, desigualdad e irregularidad.
""")
c1,c2=st.columns(2)
c1.image("Imagenes/Trafico.jpg")
c1.write("- Obtenida de:¨[IMAGEN](https://www.bing.com/images/search?view=detailV2&ccid=po%2FpCe10&id=31202A8D3099DFE9D7430746B037608E07149655&thid=OIP.po_pCe10PDkAvuXKR8QVPwAAAA&mediaurl=https%3A%2F%2Fculturacolectiva.com%2Fwp-content%2Fuploads%2Fimages%2FEKY5V45LAZDIFHHEYZS3NUIFLE.jpg&cdnurl=https%3A%2F%2Fth.bing.com%2Fth%2Fid%2FR.a68fe909ed743c3900bee5ca47c4153f%3Frik%3DVZYUB45gN7BGBw%26pid%3DImgRaw%26r%3D0&exph=315&expw=474&q=transito+cdmx&FORM=IRPRST&ck=E8F285DD881802C8295AC18A707B1905&selectedIndex=2&itb=0&cw=1111&ch=577&ajaxhist=0&ajaxserp=0)")
c2.image("Imagenes/CHOQUE.webp")
c2.write("- Obtenida de:¨[IMAGEN](https://gestion.pe/resizer/Assro17vqZ6hU2U7oo3imsuM7Nw=/980x528/smart/filters:format(jpeg):quality(75)/arc-anglerfish-arc2-prod-elcomercio.s3.amazonaws.com/public/DBU2FSNFFRABJJAP26F2GBVUGE.jpg)")

st.write("""### **Variables**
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
