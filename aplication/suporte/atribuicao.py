"""Atribuição compacta das camadas de fundo do mapa.

Os termos do OpenStreetMap e da Esri exigem que a atribuição fique visível,
então ela não é removida: fica curta, sem o prefixo do Leaflet, recolhida num
ícone (i) que mostra o texto ao passar o mouse.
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
  /* Atribuição recolhida num ícone (i); o texto aparece ao passar o mouse ou tocar */
  .leaflet-control-attribution {
    position: relative; width: 20px; height: 20px; padding: 0 !important;
    overflow: hidden; white-space: nowrap; color: transparent; font-size: 10px;
    background: rgba(255, 255, 255, 0.85) !important; border-radius: 10px; cursor: default;
  }
  .leaflet-control-attribution a { color: transparent; }
  .leaflet-control-attribution::before {
    content: "i"; position: absolute; top: 0; right: 0; width: 20px;
    font: bold 12px/20px Georgia, serif; text-align: center; color: #333;
  }
  .leaflet-control-attribution:hover {
    width: auto; height: auto; padding: 2px 8px !important; color: #333; border-radius: 4px;
  }
  .leaflet-control-attribution:hover a { color: #0078A8; }
  .leaflet-control-attribution:hover::before { display: none; }

  /* Faixa embaixo do mapa onde o ícone (i) fica, fora da área do mapa */
  .folium-map { height: calc(100% - 24px) !important; }
  .faixa-atribuicao {
    position: absolute; left: 0; right: 0; bottom: 0; height: 24px;
    display: flex; align-items: center; justify-content: flex-end; padding-right: 4px;
  }
  .faixa-atribuicao .leaflet-control-attribution { background: #eee !important; }
</style>
{% endmacro %}
{% macro script(this, kwargs) %}
  {{ this._parent.get_name() }}.attributionControl.setPrefix(false);
  // Tira o ícone (i) de cima do mapa e o põe na faixa logo abaixo
  (function () {
    var mapa = {{ this._parent.get_name() }};
    var faixa = document.createElement('div');
    faixa.className = 'faixa-atribuicao';
    faixa.appendChild(mapa.attributionControl.getContainer());
    mapa.getContainer().insertAdjacentElement('afterend', faixa);
  })();
{% endmacro %}
""")


def compacta_atribuicao(mapa):
    """Tira o prefixo 'Leaflet' e recolhe a atribuição num ícone (i)."""
    elemento = MacroElement()
    elemento._template = _TEMPLATE
    mapa.add_child(elemento)
