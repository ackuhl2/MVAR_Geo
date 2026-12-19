import streamlit as st
import geopandas as gpd
import folium
import pandas as pd
import json
import csv
import math
import time
import branca.colormap as cm
import glob
import os
import sys
APP_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, APP_DIR)
from suporte import dados

#Monta o cabeçalho
#st.sidebar.header('Filtros da Base', divider='grey')

#st.write('<style>div.reportview-container .main{padding-top:-1rem;padding-bottom: 5rem;padding-left: 0.5rem;padding-right: 0.5rem;}</style>', unsafe_allow_html=True)

# Define o caminho dos arquivos de suporte do aplicativo
path = os.path.join(APP_DIR, 'suporte', '')

# Definir o título do aplicativo
st.markdown(""" <h1 style='text-align: center; color: black;'>MVAR-Geo</h1> """, unsafe_allow_html=True )
st.markdown(""" <h2 style='text-align: center; color: red;'>A Proposal for Visualizing Georeferenced Association Rules</h2> """, unsafe_allow_html=True )

# Exibe mapa
col1, col2, col3 = st.columns([1,4,1])

with col2:
    st.image(os.path.join(path, "world.jpg"), width = 800) #use_column_width ='auto')




#Carrega as bases e guarda na sessão (as páginas também fazem isso se abertas direto)
inicio = time.time()
dados.inicializa_sessao(path)

fim = time.time()
st.caption(f'Bases carregadas em {fim - inicio:.1f} s')

#st.write(geo_mun)

#simplifica geojson
#geo_ra = gpd.read_file(os.path.join(path, "municipio.geojson"), encoding='utf-8')
#tolerance = 0.01
#geo_ra['geometry_simplificada'] = geo_ra.geometry.simplify(tolerance=tolerance)
#geo_ra = geo_ra.drop(columns=['geometry'])
#geo_ra['geometry'] = geo_ra['geometry_simplificada']
#geo_ra = geo_ra.drop(columns=['geometry_simplificada'])
#geo_ra = geo_ra.rename(columns={'codarea': 'CODMUN'})
#geo_ra.to_file(os.path.join(path, 'municipio_simplificado.geojson'), driver='GeoJSON')

#concatena arquivos pandas com geopandas
#geo_micro_old = gpd.read_file(os.path.join(path, "municipio.geojson"), encoding='utf-8')
#campos = pd.read_csv(os.path.join(path, "municipio.csv"), encoding='Latin 1', delimiter=";")
#campos = campos.astype(str)
#merged_gdf = geo_micro_old.merge(campos, on='CODMUN', how='inner')
#merged_gdf = merged_gdf.drop(columns=['CODMICRO','CODMESO','LAT','LONG','IDH2010','ESCALA_IDH','POP','AREA','DENSID','ESCALA_DENS','ALT'])
#merged_gdf.to_file(os.path.join(path, 'municipio_new.geojson'), driver='GeoJSON')
#st.write(merged_gdf)


# Para rodar localmente: streamlit run aplication/1_home.py
