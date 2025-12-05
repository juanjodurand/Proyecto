import streamlit as st


st.title("Reglamento de tránsito de la Ciudad de México")

st.write("""
# A continuación se mostrará el Reglamento de tránsito de uso exclusivo en la Ciudad de México.
---     
### El Reglamento se divide en: 
         
    1.TÍTULO PRIMERO Disposiciones Generales 
        Capítulo I. Del objeto y conceptos generales
        Capítulo II. Principios rectores
        Capítulo III. Definiciones 
    2. TÍTULO SEGUNDO De las Normas de Circulación
        Capítulo I. De la circulación de peatones
        Capítulo II. De la circulación de ciclistas
        Capítulo III. De la circulación de vehículos motorizados
        Capítulo IV. De la circulación en los carriles exclusivos
        Capítulo V. De la circulación en los carriles confinados
        Capítulo VI. De la circulación de vehículos de transporte de carga y sustancias peligrosas 
    3. TÍTULO TERCERO Del Estacionamiento y el Uso de la Infraestructura Vial
        Capítulo I. Del estacionamiento
        Capítulo II. De la utilización de la infraestructura vial
        Capítulo III. De la inmovilización, retiro y depósito de vehículos
    4. TÍTULO CUARTO De las Normas de Seguridad para la Conducción de Vehículos
        Capítulo I. De las disposiciones de seguridad
        Capítulo II. Del equipamiento obligatorio del vehículo
        Capítulo III. De la seguridad vial en zonas escolares
        Capítulo IV. Del transporte escolar, personal y turístico
        Capítulo V. De la seguridad en transporte de carga
        Capítulo VI. De la circulación de vehículos de sustancias tóxicas y peligrosas
    5. TÍTULO QUINTO Del Control del Tránsito
        Capítulo I. De los dispositivos para el control del tránsito
        Capítulo II. De la señalización vial
        Capítulo III. De la operación de sistemas tecnológicos
        6. TÍTULO SEXTO De las Sanciones y Responsabilidades
        Capítulo I. De las infracciones
        Capítulo II. De las sanciones
        Capítulo III. De la responsabilidad de los agentes y particulares
    7. Anexo 1 Dispositivos para el control del tránsito
        Señales restrictivas
        Preventivas
        Informativas
        Marcas en el pavimento
        Dispositivos auxiliares                    
---
""")

pdf_path = "datos/reglamento-de-transito-cdmx.pdf"

with open(pdf_path, "rb") as f:
    st.download_button(
        label="Descargar Reglamento de Tránsito (PDF)",
        data=f,
        file_name="reglamento-de-transito-cdmx.pdf",
        mime="application/pdf"
    )
