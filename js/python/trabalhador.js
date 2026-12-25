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
// Um pedido por vez: quem roda o código antes de o download adiantado terminar espera por ele, sem carregar tudo em dobro.
let vez = Promise.resolve();
const preparar = pacotes => (vez = vez.catch(() => {}).then(() => carregar(pacotes)));
async function carregar(pacotes) {
  const py = await (pronto = pronto || iniciar().catch(e => { pronto = null; throw e; }));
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
    const msg = String(err?.message || err).slice(0, 300);
    // No navegador, um erro de geometria do GEOS atravessa o Python em vez de virar exceção. Isso é erro do código da pessoa,
    // não falta de Python: ele volta explicado, e o próximo pedido abre um Python novo, porque este ficou pela metade.
    if (/^(Topology|IllegalArgument|IllegalState|UnsupportedOperation|Assertion\w*|GEOS)Exception/.test(msg)) {
      pronto = null; carregados.clear();
      self.postMessage({ id, fim: true, r: { ok: false, saida: '', camadas: [], verifica: null, erro: { tipo: 'GEOSException', msg, linha: null } } });
    } else self.postMessage({ id, fim: true, falha: msg });
  }
};
