# import streamlit as st
# import geopandas as gpd
# import pandas as pd
# import pydeck as pdk
# import os

# st.title("Mapa Interactivo de Alcaldías de la Ciudad de México")


# BASE_DIR = os.path.dirname(os.path.abspath(__file__))


# PROYECTO_DIR = os.path.dirname(BASE_DIR)


# ruta_geojson = os.path.join(PROYECTO_DIR, "datos", "limite-de-las-alcaldas.json")

# gdf = gpd.read_file(ruta_geojson)


# st.write("Alcaldías encontradas:", gdf["NOMGEO"])



# df_datos = pd.DataFrame({
#     "NOMGEO": gdf["NOMGEO"],
#     "VALOR": range(1, len(gdf) + 1)  
# })


# gdf = gdf.merge(df_datos, on="NOMGEO")


# gdf["coordinates"] = gdf["geometry"].apply(
#     lambda x: list(x.__geo_interface__["coordinates"])
# )


# layer = pdk.Layer(
#     "PolygonLayer",
#     gdf,
#     id="polygons",
#     get_polygon="coordinates",
#     get_fill_color="[VALOR * 15, 80, 150]",
#     get_elevation="VALOR * 50",
#     extruded=True,
#     pickable=True,
# )


# view_state = pdk.ViewState(
#     latitude=19.4326,
#     longitude=-99.1332,
#     zoom=9,
#     pitch=35,
# )


# r = pdk.Deck(
#     layers=[layer],
#     initial_view_state=view_state,
#     tooltip={"text": "Alcaldía: {NOMGEO}\nValor: {VALOR}"}
# )

# st.pydeck_chart(r)

import streamlit as st
import geopandas as gpd
import pandas as pd
import pydeck as pdk
import os

st.title("Mapa de incidencias en vias principales de la Ciudad de México")

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
PROYECTO_DIR = os.path.dirname(BASE_DIR)
ruta_geojson = os.path.join(PROYECTO_DIR, "datos", "limite-de-las-alcaldas.json")

gdf = gpd.read_file(ruta_geojson)

incidentes_por_alcaldia = {
    "Álvaro Obregón": 31 + 18 + 17 + 25,
    "Gustavo A. Madero": 22,
    "Benito Juárez": 17 + 15,
    "Miguel Hidalgo": 17,
    "Azcapotzalco": 18,
    "Coyoacán": 15,
}

df_incidentes = pd.DataFrame(list(incidentes_por_alcaldia.items()),
                             columns=["NOMGEO", "INCIDENTES"])

gdf = gdf.merge(df_incidentes, on="NOMGEO", how="left")
gdf["INCIDENTES"] = gdf["INCIDENTES"].fillna(0)

gdf["coordinates"] = gdf["geometry"].apply(
    lambda x: list(x.__geo_interface__["coordinates"])
)

layer = pdk.Layer(
    "PolygonLayer",
    gdf,
    id="polygons",
    get_polygon="coordinates",
    get_fill_color="[INCIDENTES * 10, 50, 160]",
    get_elevation="INCIDENTES * 20",
    extruded=True,
    pickable=True,
)

view_state = pdk.ViewState(
    latitude=19.4326,
    longitude=-99.1332,
    zoom=9,
    pitch=35,
)

r = pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip={"text": "Alcaldía: {NOMGEO}\nIncidentes: {INCIDENTES}"}
)

st.pydeck_chart(r)

