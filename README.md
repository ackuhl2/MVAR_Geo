# MVAR-Geo: Multidimensional Visualization of Association Rules for Geographic Data

MVAR-Geo is a prototype for mining association rules on georeferenced data and showing them as interactive choropleth maps. It accompanies the article:

> A. C. K. de Menezes, A. A. de A. Rocha, A. Plastino, V. F. Mayer. *MVAR-Geo: A Proposal for Visualizing Georeferenced Association Rules.* Journal of Internet Services and Applications (JISA), 2026. https://doi.org/10.5753/jisa.2026.6600

## What it does
- Builds rules of the form *location ⇒ attribute* and computes **support**, **confidence** and **lift** for each geographic unit.
- Maps the chosen measure with a diverging palette (lift > 1 = over-representation, lift < 1 = under-representation), with hover details, a bar chart and a table.
- Lets you change the geographic granularity (region, state, meso/micro-region, municipality, or Rio de Janeiro's administrative regions and neighborhoods), filter by area, and compare two maps side by side.

Three case studies are included, with pre-processed data in `aplication/` and `aplication/suporte/`:

| Page | Data | Period |
|---|---|---|
| COVID-19 | Ministry of Health cases and deaths, IBGE population, HDI | 2020–2022 |
| Elections | TSE presidential 2nd round, by ballot box, with HDI | 2018 and 2022 |
| Smart tourism | Anonymized mobile connections of foreign visitors in Rio de Janeiro | May/2020–Oct/2021 |

## Stack
Python, [Streamlit](https://streamlit.io) (multipage app), GeoPandas, Folium + streamlit-folium, Altair.

## Running locally
```bash
git clone https://github.com/ackuhl2/MVAR_Geo.git
cd MVAR_Geo
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
streamlit run aplication/1_home.py
```
Then open http://localhost:8501.

## Deploying on Streamlit Community Cloud
1. Sign in at https://share.streamlit.io with your GitHub account.
2. Create an app from this repository, branch `main`, main file `aplication/1_home.py`.
3. Streamlit installs `requirements.txt` and publishes the app at a public `*.streamlit.app` address.

The app uses about 450 MB of memory with all datasets loaded.

## Project layout
```
aplication/
  1_home.py            # entry page; loads all datasets into the session
  pages/               # one page per case study
  suporte/
    dados.py           # shared, cached data loading
    funcoes_mapa.py    # COVID-19 rules and maps
    funcoes_eleicoes.py# elections rules and maps
    funcoes_antenas.py # tourism rules and maps
    *.csv, *.geojson   # pre-processed data and boundaries
```

---
**License:** MIT
