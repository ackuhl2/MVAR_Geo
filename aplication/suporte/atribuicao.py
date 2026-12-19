"""Atribuição compacta das camadas de fundo do mapa.

Os termos do OpenStreetMap e da Esri exigem que a atribuição fique visível,
então ela não é removida: fica curta, em letra pequena e sem o prefixo do Leaflet.
"""
from branca.element import MacroElement, Template

OSM = '© <a href="https://www.openstreetmap.org/copyright" target="_blank">OpenStreetMap</a>'
ESRI = '© Esri'

ATRIBUICAO = {
    'OpenStreetMap': OSM,
    'Esri.WorldGrayCanvas': ESRI,
    'Esri.WorldImagery': ESRI,
}

_TEMPLATE = Template("""
{% macro header(this, kwargs) %}
<style>
  .leaflet-control-attribution { font-size: 9px; opacity: 0.8; }
</style>
{% endmacro %}
{% macro script(this, kwargs) %}
  {{ this._parent.get_name() }}.attributionControl.setPrefix(false);
{% endmacro %}
""")


def compacta_atribuicao(mapa):
    """Tira o prefixo 'Leaflet' e diminui a fonte da atribuição do mapa."""
    elemento = MacroElement()
    elemento._template = _TEMPLATE
    mapa.add_child(elemento)
