# Proyecto — Principios de Programación

Aplicación interactiva (Streamlit) sobre seguridad vial y choques en la Ciudad de México. La app reúne: introducción al problema, estudios consultados, un formulario para recopilación de datos, visualización de resultados, mapa de incidencia y recursos adicionales.

## Estructura principal del repositorio
- app.py — controlador de páginas / navegación.
- intro.py — página: introducción y contexto del problema.
- estudios.py — carga y visualización de datos consultados.
- formulario.py — formulario de recolección de datos de usuarios; guarda en datos/resultados.csv.
- resultados.py — muestra los resultados guardados (datos/resultados.csv).
- reg.py — descarga del PDF del reglamento (datos/reglamento-de-transito-cdmx.pdf).
- mapa_int.py — mapa interactivo usando geopandas y pydeck (datos/limite-de-las-alcaldas.json).
- adicionales.py — videos y recursos multimedia.
- referencias.py — lista de referencias utilizadas.
- /datos — contiene archivos de datos (CSV, geojson, PDF).  
- /Imagenes — imágenes usadas por las páginas.

Nota importante: app.py referencia rutas tipo `paginas/intro.py` etc. Actualmente los módulos .py están en la raíz del repositorio. Antes de ejecutar la app, o bien:
- Mueves los archivos .py dentro de una carpeta `paginas/`, o
- Actualizas `app.py` para apuntar a las rutas actuales (p. ej. `"intro.py"`).

## Requisitos (sugeridos)
- Python 3.8+  
Paquetes principales (instalar con pip):
- streamlit
- pandas
- geopandas
- pydeck
- fiona
- shapely

- Datos adicionales usados:
  - Datos/sara_tabla.csv (usado por estudios.py)
  - datos/limite-de-las-alcaldas.json (geojson para mapa_int.py)
  - datos/reglamento-de-transito-cdmx.pdf (descarga desde reg.py)
  - /Imagenes/... (imagenes referenciadas en intro.py)

Ejemplo rápido para crear resultados.csv:
echo "Nombre,Edad,Nivel de confianza,Red Social,Delegaciones,Seguro,Vacantes,Escolaridad,Experiencia,Discriminación,Choque,Fecha de Incidentes,Compartir Datos" > datos/resultados.csv

(Ajusta según tu sistema operativo.)

## Cómo ejecutar
1. Clona el repositorio:
   git clone https://github.com/juanjodurand/Proyecto.git
2. Entra al directorio:
   cd Proyecto
3. (Opcional) Mueve las páginas a `paginas/` o edita app.py para usar las rutas actuales.
4. Asegura que `datos/` y `Imagenes/` contienen los archivos esperados.
5. Ejecuta la app:
   streamlit run app.py

## Contacto
Autor: Juan José Durand e Israel Adrián Salinas
Repositorio: https://github.com/juanjodurand/Proyecto

Licencia: añadir archivo LICENSE (ej. MIT) si desea publicar con licenciamiento explícito.
