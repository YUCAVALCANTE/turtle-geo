// Turtle.geo: roda o Python (Pyodide) fora da página. Um laço infinito não trava a tela: o jogo encerra este worker e abre outro.
// O Pyodide e as bibliotecas vêm do jsDelivr, só quando a pessoa abre a primeira missão com código.
// O código da pessoa não alcança a rede nem a página: o módulo "js" do Python recebe um objeto quase vazio.
const BASE = 'https://cdn.jsdelivr.net/pyodide/v0.27.2/full/';
importScripts(BASE + 'pyodide.js');

// Conjuntos por assunto. geopandas e networkx entram pelo arquivo, sem as dependências que o jogo não usa (fiona, matplotlib).
const CONJUNTOS = {
  shapely: { nomes: ['numpy', 'shapely'] },
  pyproj: { nomes: ['numpy', 'shapely', 'pyproj'] },
  geopandas: { nomes: ['numpy', 'pandas', 'shapely', 'pyproj', 'packaging'], rodas: ['geopandas-1.0.1-py3-none-any.whl'] },
  networkx: { nomes: ['numpy'], rodas: ['networkx-3.4.2-py3-none-any.whl'] },
  numpy: { nomes: ['numpy'] },
  pandas: { nomes: ['numpy', 'pandas'] },
};
let pronto = null, rodar = null;
const carregados = new Set();

async function iniciar() {
  const py = await loadPyodide({ indexURL: BASE, jsglobals: { setTimeout: (...a) => setTimeout(...a), clearTimeout: n => clearTimeout(n), Object } });
  const txt = await (await fetch(new URL('preludio.py', self.location.href))).text();
  const ns = py.globals.get('dict')();
  ns.set('__name__', 'preludio');
  py.runPython(txt, { globals: ns });
  rodar = ns.get('_rodar');
  return py;
}
async function preparar(pacotes) {
  const py = await (pronto = pronto || iniciar());
  for (const p of pacotes || []) {
    if (carregados.has(p)) continue;
    const c = CONJUNTOS[p];
    await py.loadPackage([...c.nomes, ...(c.rodas || []).map(r => BASE + r)], { messageCallback: () => {} });
    if (p === 'geopandas') py.runPython('import geopandas');
    carregados.add(p);
  }
}

self.onmessage = async e => {
  const { id, tipo, pedido } = e.data;
  try {
    await preparar(pedido?.pacotes);
    if (tipo === 'preparar') { self.postMessage({ id, fim: true }); return; }
    self.postMessage({ id, fase: 'rodando' });
    self.postMessage({ id, fim: true, r: JSON.parse(rodar(JSON.stringify(pedido))) });
  } catch (err) {
    self.postMessage({ id, fim: true, falha: String(err?.message || err).slice(0, 300) });
  }
};
