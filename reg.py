import streamlit as st

st.title("Reglamento de tránsito de la Ciudad de México")

st.write("""
# A continuación se mostrará el Reglamento de tránsito de uso exclusivo en la Ciudad de México.
---     
### El Reglamento se divide en: 
1.
2.
3.
4.
5.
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
