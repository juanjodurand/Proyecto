import streamlit as st 

pages = [
    st.Page("paginas/intro.py",
            title= "Introducción a la problematica"),
    st.Page("paginas/adicionales.py",
            title="Recursos adicionales"),
    st.Page("paginas/estudios.py",
            title="estudios consultados"),
    st.Page("paginas/formulario.py",
            title="Instrumentos de Medicion"),  
    st.Page("paginas/resultados.py",
            title="Resultados del Instrumento"),
    st.Page("paginas/referencias.py",
            title="referencias consultadas")
   
    
    
    ]
pg= st.navigation(pages)
pg.run()