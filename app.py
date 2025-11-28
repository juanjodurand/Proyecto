import streamlit as st

pages= [
    st.Page("paginas/introducción.py",
            title="Introducción a la problemática"),
    st.Page("paginas/adicionales.py",
            title = "Recursos Adicionales"),
    st.Page("paginas/estudios.py",
            title = "Estudios consultados"),
    st.Page("paginas/referencias.py",
        title = "Referencias consulatadas")
        ]
pg = st.navigation(pages)
pg.run()
