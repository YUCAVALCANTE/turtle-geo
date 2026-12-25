// Turtle.geo: o projeto final (mundo 10). Nota por critério e os arquivos do atlas para levar embora.
import { L, tx } from './i18n.js';
import { h, icone } from './ui.js';

// Pesos da rubrica do GDD. Quem resolve sozinho, mesmo depois de tentar várias vezes, leva o critério inteiro;
// quem precisou da resposta pronta leva 60%. Com 75 o atlas conta, e dá para refazer quantas vezes quiser.
export const RUBRICA = { fonte: 20, validacao: 25, procedimento: 30, leitura: 25 };
export const MINIMO = 75;
const NOMES = {
  fonte: ['Pergunta, fonte e licença', 'Question, source and licence'],
  validacao: ['Validação de CRS e unidades', 'Checking CRS and units'],
  procedimento: ['Procedimento e testes', 'Procedure and tests'],
  leitura: ['Mapa e leitura', 'Map and reading'],
};
// rubrica própria (o projeto do Mar Alto): [{ id, peso, nome }]
const criterios = r => r ? r.map(c => [c.id, c.peso, tx(c.nome)]) : Object.entries(RUBRICA).map(([k, p]) => [k, p, L(...NOMES[k])]);
export const pontos = (notas, r) => criterios(r).reduce((s, [k, p]) => s + Math.round(p * (notas[k] ?? 0)), 0);

export function tabelaRubrica(notas, r) {
  const n = pontos(notas, r), seu = r ? L('Sua carta', 'Your chart') : L('Seu atlas', 'Your atlas');
  return h('table', { class: 'rubrica' }, h('caption', {}, n >= MINIMO ? `${seu}: ${n} ${L('de', 'out of')} 100` : `${seu}: ${n} ${L('de', 'out of')} 100. ${L('O mínimo é', 'The minimum is')} ${MINIMO}.`),
    h('tbody', {}, criterios(r).map(([k, p, nome]) => h('tr', {}, h('th', { scope: 'row' }, nome), h('td', {}, `${Math.round(p * (notas[k] ?? 0))}/${p}`)))));
}

// O SVG do jogo depende do CSS da página; para abrir fora daqui, cada peça leva o próprio estilo.
const PROPS = ['fill', 'fill-opacity', 'stroke', 'stroke-width', 'stroke-dasharray', 'stroke-linecap', 'stroke-linejoin', 'stroke-opacity', 'opacity', 'font-family', 'font-size', 'font-weight', 'text-anchor', 'paint-order', 'letter-spacing'];
export function svgSolto(svg) {
  const c = svg.cloneNode(true), a = [svg, ...svg.querySelectorAll('*')], b = [c, ...c.querySelectorAll('*')];
  a.forEach((x, i) => {
    if (x.closest('defs')) return;
    const e = getComputedStyle(x);
// como atributos, e não como style: a política de segurança da página recusa o atributo style
    for (const k of PROPS) { const v = e.getPropertyValue(k); if (v && v !== 'normal' && v !== 'auto') b[i].setAttribute(k, v.replace(/url\(["'][^"'#]*#/g, m => `url(${m[4]}#`)); }
    b[i].removeAttribute('class');
  });
  c.setAttribute('xmlns', 'http://www.w3.org/2000/svg');
  const [, , w, alt] = svg.getAttribute('viewBox').split(/\s+/);
  c.setAttribute('width', w); c.setAttribute('height', alt);
  return new XMLSerializer().serializeToString(c);
}

const baixar = (nome, tipo, txt) => {
  const a = h('a', { href: URL.createObjectURL(new Blob([txt], { type: `${tipo};charset=utf-8` })), download: nome });
  document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
};

// "imprimir" só existe no jogo: no roteiro baixado, ele vira um mapa do Matplotlib.
const CABECALHO = () => L(`# Atlas de uma expedição, feito no Turtle.geo
# Precisa de: pip install geopandas matplotlib
# Deixe este arquivo na mesma pasta de municipios.csv
import matplotlib.pyplot as plt

_eixo = plt.subplots(figsize=(8, 8))[1]
_cores = {"mar": "#4f93b0", "sol": "#e3a13a", "urucum": "#c8442c", "mata": "#5d8f7a", "tinta": "#1d1b18", "areia": "#e8c97a"}
def imprimir(camada, tinta="mar", nome=None, **_):
    camada.to_crs(4326).plot(ax=_eixo, color=_cores[tinta], label=nome, markersize=14)

`, `# Atlas of an expedition, made in Turtle.geo
# Needs: pip install geopandas matplotlib
# Keep this file in the same folder as municipalities.csv
import matplotlib.pyplot as plt

_axis = plt.subplots(figsize=(8, 8))[1]
_colours = {"sea": "#4f93b0", "sun": "#e3a13a", "annatto": "#c8442c", "forest": "#5d8f7a", "ink": "#1d1b18", "sand": "#e8c97a"}
def stamp(layer, ink="sea", name=None, **_):
    layer.to_crs(4326).plot(ax=_axis, color=_colours[ink], label=name, markersize=14)

`);
const FIM = () => L('\n\n_eixo.legend()\nplt.savefig("mapa.png", dpi=150)\n', '\n\n_axis.legend()\nplt.savefig("map.png", dpi=150)\n');

const leiame = (p, notas, ex) => {
  const linhas = Object.entries(RUBRICA).map(([k, v]) => `| ${L(...NOMES[k])} | ${Math.round(v * (notas[k] ?? 0))}/${v} |`).join('\n');
  return L(`# Atlas de uma expedição

## Pergunta
Quais sedes municipais do estado escolhido ficam a mais do limite, em km, da sede da capital, em linha reta?

## Dados
${tx(ex.fonte)}
Colunas: código do IBGE, nome, UF, latitude, longitude e se é capital. Coordenadas em graus (EPSG:4326).

## Método
1. Filtrar os municípios de um estado.
2. Projetar os pontos para o UTM da região, em metros.
3. Medir a distância em linha reta até a capital e comparar com o limite.

O estado, o limite e o CRS usados estão nas primeiras linhas de \`atlas.py\`.

## Conferências
- O estado tem o mesmo número de municípios do arquivo original.
- A distância medida bate com a do \`Geod\` (Terra curva, GRS80) com erro menor que 0,7%.

## Resultado
\`\`\`
${p.saida.trim()}
\`\`\`

## Ressalvas
- O ponto é a sede do município. A zona rural não aparece.
- A distância é em linha reta: não considera estradas, rios nem tempo de viagem.
- Longe da capital não quer dizer sem acesso a serviços.

## Nota no Turtle.geo
| Critério | Pontos |
| --- | --- |
${linhas}
`, `# Atlas of an expedition

## Question
Which municipal seats in the chosen state are farther than the limit, in km, from the capital's seat, in a straight line?

## Data
${tx(ex.fonte)}
Columns: IBGE code, name, state, latitude, longitude and whether it is a capital. Coordinates in degrees (EPSG:4326).

## Method
1. Filter the municipalities of one state.
2. Project the points to the local UTM, in metres.
3. Measure the straight-line distance to the capital and compare it with the limit.

The state, limit and CRS used are in the first lines of \`atlas.py\`.

## Checks
- The state has the same number of municipalities as the original file.
- The measured distance matches \`Geod\` (curved Earth, GRS80) with an error under 0.7%.

## Result
\`\`\`
${p.saida.trim()}
\`\`\`

## Caveats
- The point is the municipality's seat. Rural areas do not show.
- Distance is in a straight line: it ignores roads, rivers and travel time.
- Far from the capital does not mean without access to services.

## Score in Turtle.geo
| Criterion | Points |
| --- | --- |
${linhas}
`);
};

// A Carta do Mar Alto: o roteiro junta as quatro etapas, e o leia-me é o texto que o código da pessoa escreveu.
const CARTA = () => L(`# Carta do Mar Alto, feita no Turtle.geo
# Precisa de: pip install pyproj matplotlib
# Deixe este arquivo na mesma pasta de municipios.csv
import matplotlib.pyplot as plt

_eixo = plt.subplots(figsize=(8, 8))[1]
_cores = {"mar": "#4f93b0", "sol": "#e3a13a", "urucum": "#c8442c", "mata": "#5d8f7a", "tinta": "#1d1b18", "areia": "#e8c97a"}
def imprimir(lugares, tinta="mar", nome=None, **_):
    _eixo.scatter([p["lon"] for p in lugares], [p["lat"] for p in lugares], color=_cores[tinta], label=nome, s=14)

`, `# High Seas chart, made in Turtle.geo
# Needs: pip install pyproj matplotlib
# Keep this file in the same folder as municipalities.csv
import matplotlib.pyplot as plt

_axis = plt.subplots(figsize=(8, 8))[1]
_colours = {"sea": "#4f93b0", "sun": "#e3a13a", "annatto": "#c8442c", "forest": "#5d8f7a", "ink": "#1d1b18", "sand": "#e8c97a"}
def stamp(places, ink="sea", name=None, **_):
    _axis.scatter([p["lon"] for p in places], [p["lat"] for p in places], color=_colours[ink], label=name, s=14)

`);

export function botoesAtlas(p, notas, ex) {
  const [nomeCsv, csv] = Object.entries(tx(ex.arquivos))[0];
  const b = (rot, fn) => h('button', { class: 'btn alt mini', type: 'button', onclick: fn }, icone('baixar'), rot);
  return h('div', { class: 'atlas-arquivos', role: 'group', 'aria-label': p.junta ? L('Baixar a carta', 'Download the chart') : L('Baixar o atlas', 'Download the atlas') },
    b(L('Roteiro (.py)', 'Script (.py)'), () => p.junta ? baixar(L('carta.py', 'chart.py'), 'text/x-python', CARTA() + p.junta + p.codigo.trimEnd() + FIM()) : baixar('atlas.py', 'text/x-python', CABECALHO() + p.codigo.trimEnd() + FIM())),
    b(L('Mapa (.svg)', 'Map (.svg)'), () => baixar(L('mapa.svg', 'map.svg'), 'image/svg+xml', p.svg)),
    b('README.md', () => baixar('README.md', 'text/markdown', p.junta ? `${p.saida.trim()}\n` : leiame(p, notas, ex))),
    b(L('Dados (.csv)', 'Data (.csv)'), () => baixar(nomeCsv, 'text/csv', csv)));
}
