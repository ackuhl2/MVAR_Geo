"""Carga das bases do MVAR-Geo, compartilhada entre a Home e as páginas.

As páginas leem os dados de st.session_state. Antes, só a Home preenchia a
sessão, e abrir uma página direto pelo link quebrava. Agora qualquer página
chama inicializa_sessao(), que carrega o que faltar (com cache do Streamlit).
"""
import os

import geopandas as gpd
import pandas as pd
import streamlit as st

from suporte import funcoes_mapa


@st.cache_data
def antenas(path):
    df = pd.read_csv(os.path.join(path, "dfra.csv"), encoding='utf-8', delimiter=",")
    df2 = pd.read_csv(os.path.join(path, "dfbairro.csv"), encoding='utf-8', delimiter=",")
    df3 = pd.read_csv(os.path.join(path, "dfantenas.csv"), encoding='utf-8', delimiter=",")
    return df, df2, df3


@st.cache_data
def precovid(path):
    return pd.read_csv(os.path.join(path, "precovid.csv"), encoding='utf-8', delimiter=",")


@st.cache_data
def eleicoes(path):
    return pd.read_csv(os.path.join(path, "eleicoes.csv"), encoding='Latin 1', delimiter=",")


@st.cache_data
def geo_coordenadas(path):
    geo_uf = gpd.read_file(os.path.join(path, "uf.geojson"), encoding='utf-8')
    geo_meso = gpd.read_file(os.path.join(path, "mesoregiao.geojson"), encoding='utf-8')
    geo_micro = gpd.read_file(os.path.join(path, "microregiao.geojson"), encoding='utf-8')
    geo_regiao = gpd.read_file(os.path.join(path, "regiao.geojson"), encoding='utf-8')
    geo_ra = gpd.read_file(os.path.join(path, "ra.geojson"), encoding='utf-8')
    geo_bairro = gpd.read_file(os.path.join(path, "bairro.geojson"), encoding='utf-8')
    geo_mun = gpd.read_file(os.path.join(path, "municipio.geojson"), encoding='utf-8')
    return geo_uf, geo_meso, geo_micro, geo_regiao, geo_ra, geo_bairro, geo_mun


@st.cache_data
def covid(precovid):
    ordem = {'MUITO BAIXA': 1, 'BAIXA': 2, 'MEDIA': 3, 'ALTA': 4, 'MUITO ALTA': 5}
    faixas, covid = funcoes_mapa.preparaBase([], precovid)
    faixas = faixas.assign(ord=faixas['categoria'].map(ordem)).sort_values(['ord']).drop(columns=['ord'])
    return faixas, covid


def inicializa_sessao(path):
    """Preenche st.session_state com todas as bases, se ainda não estiverem lá."""
    if 'eleicoes' in st.session_state:
        return
    df_precovid = precovid(path)
    dfra, dfbairro, dfantenas = antenas(path)
    df_eleicoes = eleicoes(path)
    faixas, df_covid = covid(df_precovid)
    geo_uf, geo_meso, geo_micro, geo_regiao, geo_ra, geo_bairro, geo_mun = geo_coordenadas(path)

    st.session_state.update({
        'faixas': faixas, 'covid': df_covid, 'precovid': df_precovid,
        'geo_uf': geo_uf, 'geo_meso': geo_meso, 'geo_micro': geo_micro,
        'geo_regiao': geo_regiao, 'geo_ra': geo_ra, 'geo_bairro': geo_bairro,
        'geo_mun': geo_mun, 'dfra': dfra, 'dfbairro': dfbairro,
        'dfantenas': dfantenas, 'eleicoes': df_eleicoes,
    })
