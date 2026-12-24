// Turtle.geo: o mapa de dados. Imprime camadas GeoJSON numa folha com grade de coordenadas, norte, escala e legenda.
// A cor nunca é o único sinal: cada tinta tem o próprio desenho (hachura nas áreas, forma nos pontos) e todo mapa tem
// uma descrição em tabela. Camadas em metros (sem sistema de referência) aparecem numa grade de metros.
import { L, tx, getLang } from './i18n.js';
import { h, s, limpar } from './ui.js';

export const COR = { mar: '#4f93b0', sol: '#e3a13a', urucum: '#c8442c', mata: '#5d8f7a', tinta: '#1d1b18', areia: '#e8c97a' };
const NOME_TINTA = { mar: ['mar', 'sea'], sol: ['sol', 'sun'], urucum: ['urucum', 'annatto'], mata: ['mata', 'forest'], tinta: ['tinta preta', 'black ink'], areia: ['areia', 'sand'] };
// imagens de satélite: água, chão e mata, do claro ao escuro; a mata é verde, a perda de mata é urucum
const RAMPA_V = ['#a9cbd6', '#f0dfb0', '#c3cc82', '#7d9f62', '#3a634b'];
const RAMPA = ['#f7e6c4', '#ecc27c', '#d98a4a', '#b8482c', '#6e2316'];
let serie = 0, BASES = {};
export const registrarBases = b => { BASES = b || {}; }; // contornos de fundo usados por nome nas lições
const num = (v, c = 2) => (Math.abs(v) < 1e-9 ? 0 : v).toLocaleString(getLang() === 'en' ? 'en-US' : 'pt-BR', { maximumFractionDigits: c, minimumFractionDigits: 0 });
export const grau = (v, eixo) => `${num(Math.abs(v), 3)}° ${Math.abs(v) < 1e-9 ? '' : eixo === 'lat' ? (v < 0 ? 'S' : 'N') : (v < 0 ? L('O', 'W') : L('L', 'E'))}`.trim();

function passoBonito(x) { const p = 10 ** Math.floor(Math.log10(x)); return [1, 2, 5, 10].map(k => k * p).find(k => k >= x) || 10 * p; }
const coords = function* (g) {
  if (!g) return;
  if (g.type === 'GeometryCollection') { for (const q of g.geometries) yield* coords(q); return; }
  const anda = function* (c) { if (typeof c[0] === 'number') yield c; else for (const q of c) yield* anda(q); };
  yield* anda(g.coordinates);
};
export function limites(camadas) {
  let b = null;
  for (const c of camadas) for (const f of c.feicoes || []) for (const [x, y] of coords(f.g)) b = b ? [Math.min(b[0], x), Math.min(b[1], y), Math.max(b[2], x), Math.max(b[3], y)] : [x, y, x, y];
  return b;
}
const folga = (b, k = .12) => { const dx = Math.max(b[2] - b[0], (b[3] - b[1]) * .3, 1e-3) * k, dy = Math.max(b[3] - b[1], (b[2] - b[0]) * .3, 1e-3) * k; return [b[0] - dx, b[1] - dy, b[2] + dx, b[3] + dy]; };

const TIPOS = { Point: ['ponto', 'point'], MultiPoint: ['pontos', 'points'], LineString: ['linha', 'line'], MultiLineString: ['linhas', 'lines'], Polygon: ['polígono', 'polygon'], MultiPolygon: ['polígonos', 'polygons'], GeometryCollection: ['geometrias misturadas', 'mixed geometries'] };

// filete claro por baixo do símbolo, para o ponto não virar borrão em cima de costa, divisa ou alcance
function filete(t, x, y, r) {
  if (t === 'tinta' || r < 5) return null;
  const f = simbolo(t, x, y, r); f.setAttribute('stroke', '#fbf5e8'); f.setAttribute('stroke-width', 5.4); return f;
}
function simbolo(t, x, y, r = 8, cor = null) {
  const a = { fill: cor || COR[t], stroke: COR.tinta, 'stroke-width': r < 5 ? 1.3 : 2.4, 'stroke-linejoin': 'round' };
  if (t === 'urucum') return s('path', { d: `M${x} ${y - r - 2}l${r + 1} ${r + 2}l${-r - 1} ${r + 2}l${-r - 1} ${-r - 2}z`, ...a });
  if (t === 'sol' || t === 'areia') return s('rect', { x: x - r + 1, y: y - r + 1, width: 2 * r - 2, height: 2 * r - 2, ...a });
  if (t === 'mata') return s('path', { d: `M${x} ${y - r - 1}l${r + 1} ${2 * r}h${-2 * r - 2}z`, ...a });
  if (t === 'tinta') { const d = `M${x - r + 1} ${y - r + 1}l${2 * r - 2} ${2 * r - 2}m0 ${-2 * r + 2}l${-2 * r + 2} ${2 * r - 2}`; return s('g', { 'stroke-linecap': 'round' }, s('path', { d, stroke: '#fbf5e8', 'stroke-width': 9 }), s('path', { d, stroke: COR.tinta, 'stroke-width': 4.5 })); }
  return s('circle', { cx: x, cy: y, r: r - 1, ...a });
}
function padroes(id) {
  const p = (t, tam, ...f) => s('pattern', { id: `${id}-${t}`, width: tam, height: tam, patternUnits: 'userSpaceOnUse' }, s('rect', { width: tam, height: tam, fill: COR[t], 'fill-opacity': t === 'tinta' ? .16 : .62 }), ...f);
  const l = (d, w = 1.6) => s('path', { d, stroke: COR.tinta, 'stroke-width': w, fill: 'none', 'stroke-opacity': .75 });
  return s('defs', {},
    // a borda entalhada: um tremor pequeno e fixo no contorno, como a goiva na madeira
    s('filter', { id: `${id}-goiva`, x: '-5%', y: '-5%', width: '110%', height: '110%' }, s('feTurbulence', { type: 'fractalNoise', baseFrequency: .045, numOctaves: 2, seed: 4, result: 'n' }), s('feDisplacementMap', { in: 'SourceGraphic', in2: 'n', scale: 7, xChannelSelector: 'R', yChannelSelector: 'G' })),
    p('mar', 14, l('M1 8q3-4 6 0', 1.5)), p('sol', 10, s('circle', { cx: 5, cy: 5, r: 1.3, fill: COR.tinta })),
    p('urucum', 9, l('M-2 11L11-2')), p('mata', 12, l('M3 9l3-5l3 5', 1.5)), p('tinta', 8, l('M0 4h8', 1.6)), p('areia', 12, s('circle', { cx: 3, cy: 3, r: 1, fill: COR.tinta }), s('circle', { cx: 9, cy: 9, r: 1, fill: COR.tinta })),
    ...RAMPA_V.map((c, k) => s('pattern', { id: `${id}-v${k}`, width: 12, height: 12, patternUnits: 'userSpaceOnUse' }, s('rect', { width: 12, height: 12, fill: c }), [l('M1 7q3-4 6 0', 1.1), s('circle', { cx: 6, cy: 6, r: 1, fill: COR.tinta, 'fill-opacity': .6 }), l('M6 9V4', 1), l('M4 8l2-4l2 4', 1), null][k])),
    ...RAMPA.map((c, k) => s('pattern', { id: `${id}-r${k}`, width: 12, height: 12, patternUnits: 'userSpaceOnUse' }, s('rect', { width: 12, height: 12, fill: c }),
      k ? s('path', { d: [null, 'M0 12L12 0', 'M0 6h12M0 12h12', 'M0 12L12 0M0 0L12 12', 'M0 4h12M0 8h12M4 0v12M8 0v12'][k], stroke: k > 2 ? '#fbf5e8' : COR.tinta, 'stroke-opacity': .55, 'stroke-width': 1.1, fill: 'none' }) : null)));
}

// Quebras das classes de um mapa temático
export function quebras(valores, esquema = 'quantis', k = 4) {
  const v = valores.filter(x => typeof x === 'number').sort((a, b) => a - b);
  if (!v.length) return [];
  const u = [...new Set(v)]; k = Math.min(k, u.length);
  const q = [];
  for (let i = 1; i <= k; i++) q.push(esquema === 'iguais' ? v[0] + ((v[v.length - 1] - v[0]) * i) / k : v[Math.min(v.length - 1, Math.ceil((v.length * i) / k) - 1)]);
  return [...new Set(q)];
}
// cortes escolhidos no código: a última classe vai sempre até o maior valor
const comMaximo = (cortes, fs) => { const m = Math.max(...fs.map(f => (typeof f.v === 'number' ? f.v : -Infinity))); return m > cortes[cortes.length - 1] ? [...cortes, m] : cortes; };
const classeDe = (x, q) => { const i = q.findIndex(b => x <= b + 1e-9); return i < 0 ? q.length - 1 : i; };
const tomDe = (i, n) => n === 1 ? 2 : Math.round((i * (RAMPA.length - 1)) / (n - 1));

/* def: { janela?, unidade?, base?: [camadas de fundo], camadas: [...], titulo?, fonte?, esquema?, classes?, rotulos?, aoClicar? } */
export function mapaDados(def = {}) {
  const id = `mp${++serie}`;
  const quadro = h('div', { class: 'mapa-quadro' }), chave = h('ul', { class: 'mapa-chave' }), legenda = h('div', { class: 'mapa-legenda' }), avisos = h('div', { class: 'mapa-avisos' }), tabela = h('div', { class: 'mapa-tabela' });
  const el = h('figure', { class: `mapa-dados ${def.classe || ''}` }, def.titulo ? h('figcaption', {}, tx(def.titulo)) : null, quadro, chave, avisos, legenda, tabela);
  let P = null, modo = 0, assunto = ''; // modo: 0 nomes, 1 números nos pontos, 2 letras nas áreas; não muda enquanto o mapa é o mesmo

  function desenhar(novas, op = {}) {
    // a prensa bate só quando a bancada abre ou o código roda; arrastar um controle não pode piscar o mapa
    el.classList.toggle('sem-prensa', el.isConnected && !op.prensa);
    const cam = (novas || def.camadas || []).filter(c => c.visivel !== false);
    const base = typeof def.base === 'string' ? BASES[def.base] || [] : def.base || [];
    const metros = (def.unidade || (cam.length && cam.every(c => c.unidade === 'metros') ? 'metros' : 'graus')) === 'metros';
    const grade = cam.find(c => c.grade);
    // no celular a folha é desenhada menor e mais alta, com letra, ponto e traço em tamanho de ler; nas missões e no tablet
    // só as letras crescem; a imagem de satélite ocupa a folha inteira
    const cel = matchMedia('(max-width: 700px)').matches;
    const W = cel ? Math.round(Math.min(420, Math.max(336, innerWidth * 1.05))) : 640;
    // mapa cheio de áreas com nome: folha mais alta, para a rosa e a escala ficarem fora das áreas
    const muitosNomes = cam.some(c => c.feicoes?.length > 6 && c.feicoes.length <= 14 && c.feicoes.every(f => f.n && /Polygon/.test(f.g?.type)));
    const pontosComNome = new Set(cam.flatMap(c => c.feicoes?.length <= 14 ? c.feicoes.filter(f => f.n && f.g?.type === 'Point').map(f => tx(f.n)) : [])).size;
    // folha estreita e cheia: símbolo menor abre lugar para o número e para a letra da área
    const areasComNome = cam.some(c => c.feicoes?.length <= 14 && c.feicoes.some(f => f.n && /Polygon/.test(f.g?.type)));
    const rPonto = cel && pontosComNome > 6 ? 8 - (W < 380 ? 1.5 : 0) - (areasComNome ? 1.5 : 0) : 8;
    const novo = [cel, ...cam.map(c => c.feicoes?.length <= 14 && c.rotulos !== false ? c.feicoes.map(f => tx(f.n)).join() : '')].join().split(',').sort().join();
    if (novo !== assunto) { assunto = novo; modo = 0; }
    const corpo = cel ? (muitosNomes && W < 380 ? 15 : 16) : /mapa-missao/.test(def.classe || '') || matchMedia('(max-width: 900px)').matches ? 23 : 17;
    const cheia = grade && !def.janela;
    const M = cheia ? { l: 12, r: 12, t: 12, b: 12 } : { l: cel ? (muitosNomes ? 50 : 63) : corpo === 23 ? 78 : 70, r: 12, t: 12, b: 30 };
    const H = cheia ? Math.min(560, 24 + ((W - 24) * grade.grade.length) / grade.grade[0].length) : cel ? Math.round(W * (muitosNomes || pontosComNome > 8 ? .97 : .82)) : muitosNomes ? 540 : 440;
    const tom = grade && grade.tinta !== 'urucum' ? 'v' : 'r';
    const deCima = b => [b[0], b[1], b[2], b[3] + (b[3] - b[1]) * .24]; // lugar para a rosa, sem cobrir nenhuma área
    let j = op.janela || (muitosNomes ? deCima(folga(limites(cam), .05)) : def.janela) || null;
    if (!metros && def.unidade !== 'metros' && j == null) { const todo = [...base.filter(c => c.papel !== 'vizinho'), ...cam], f = limites(cam), t = limites(todo), b = def.focar && f && f[3] - f[1] < (t[3] - t[1]) * .5 ? f : t; // foco que já toma meio país mostra o país inteiro
      j = b ? folga(b) : [-74, -34, -34, 6]; }
    if (metros && (j == null || (def.unidade !== 'metros' && def.janela))) { const b = limites(cam); j = b ? folga(b) : [0, 0, 1000, 700]; }
    // a divisa de fora das áreas não pode correr colada na moldura
    const areas = limites(cam.filter(c => c.feicoes?.length > 1 && c.feicoes.every(f => /Polygon/.test(f.g?.type || ''))));
    if (!grade && !metros && areas && j[1] - areas[1] < (j[3] - j[1]) * .2 && areas[1] - j[1] < (j[3] - j[1]) * .13) j = [j[0], areas[1] - (j[3] - j[1]) * .15, j[2], j[3]];
    if (grade && !def.janela) j = [0, 0, grade.grade[0].length, grade.grade.length];
    // proporção certa: um grau de longitude encolhe com a latitude
    const kx = metros || grade ? 1 : Math.cos((((j[1] + j[3]) / 2) * Math.PI) / 180);
    const w = W - M.l - M.r, a = H - M.t - M.b;
    const e = Math.min(w / ((j[2] - j[0]) * kx), a / (j[3] - j[1]));
    const cx = (j[0] + j[2]) / 2, cy = (j[1] + j[3]) / 2;
    j = [cx - w / 2 / e / kx, cy - a / 2 / e, cx + w / 2 / e / kx, cy + a / 2 / e];
    const X = x => M.l + (x - j[0]) * kx * e, Y = y => M.t + (j[3] - y) * e;
    P = { X, Y, inv: (px, py) => [j[0] + (px - M.l) / kx / e, j[3] - (py - M.t) / e], janela: j, metros };
    const dentro = ([x, y]) => x >= j[0] && x <= j[2] && y >= j[1] && y <= j[3];
    const linha = (c, fecha) => c.length ? `M${c.map(([x, y]) => `${X(x).toFixed(1)} ${Y(y).toFixed(1)}`).join('L')}${fecha ? 'Z' : ''}` : '';
    const d = g => g.type === 'LineString' ? linha(g.coordinates) : g.type === 'MultiLineString' ? g.coordinates.map(c => linha(c)).join('') : g.type === 'Polygon' ? g.coordinates.map(c => linha(c, true)).join('') : g.type === 'MultiPolygon' ? g.coordinates.flat().map(c => linha(c, true)).join('') : '';
    const partes = g => !g ? [] : g.type === 'GeometryCollection' ? g.geometries.flatMap(partes) : [g];

    const tracos = [];
    const riscar = (g, peso) => { for (const c of g.type === 'LineString' ? [g.coordinates] : g.type === 'Polygon' || g.type === 'MultiLineString' ? g.coordinates : g.type === 'MultiPolygon' ? g.coordinates.flat() : []) for (let i = 1; i < c.length; i++) tracos.push([X(c[i - 1][0]), Y(c[i - 1][1]), X(c[i][0]), Y(c[i][1]), peso, /Line/.test(g.type) ? 5 : 0]); }; // o último número é a meia largura do traço

    // grade de coordenadas
    const gr = s('g', { class: 'm-grade' });
    if (!grade) {
      const px = passoBonito((j[2] - j[0]) / (cel ? 3.4 : 5)), py = passoBonito((j[3] - j[1]) / 4);
      for (let x = Math.ceil(j[0] / px) * px; x <= j[2]; x += px) gr.append(s('path', { d: `M${X(x)} ${M.t}V${H - M.b}` }), X(x) > W - 24 || X(x) < 24 ? '' : s('text', { x: X(x), y: H - 10, 'text-anchor': 'middle' }, metros ? num(x, 0) : grau(+x.toFixed(6), 'lon')));
      for (let y = Math.ceil(j[1] / py) * py; y <= j[3]; y += py) gr.append(s('path', { d: `M${M.l} ${Y(y)}H${W - M.r}` }), s('text', { x: M.l - 9, y: Y(y) + 4, 'text-anchor': 'end' }, metros ? num(y, 0) : grau(+y.toFixed(6), 'lat')));
    }
    const g = s('g', { 'clip-path': `url(#${id}-c)` }), fundo = s('g', { class: 'm-fundos', filter: `url(#${id}-goiva)` });
    g.append(fundo);
    for (const c of base) for (const f of c.feicoes) for (const q of partes(f.g)) riscar(q, .8), fundo.append(/Point/.test(q.type) ? simbolo('tinta', X(q.coordinates[0]), Y(q.coordinates[1]), 5) : s('path', { d: d(q), class: `m-praia m-${c.papel || 'terra'}` }), s('path', { d: d(q), class: `m-base m-${c.papel || 'terra'}` }));
    if (grade) {
      const v = grade.grade, nx = v[0].length, ny = v.length, lx = (j2 => (X(j2[2]) - X(j2[0])) / nx)(def.janela || [0, 0, nx, ny]), todos = v.flat().filter(x => x != null);
      const q = quebras(todos, grade.esquema || 'iguais', new Set(todos).size <= 5 ? 5 : 5); grade._q = q;
      const [ox, oy] = def.janela ? [X(def.janela[0]), Y(def.janela[3])] : [X(0), Y(ny)];
      const ly = def.janela ? (Y(def.janela[1]) - Y(def.janela[3])) / ny : lx;
      v.forEach((lin, i) => lin.forEach((x, k) => g.append(s('rect', { x: ox + k * lx, y: oy + i * ly, width: lx + .4, height: ly + .4, class: 'm-pixel', fill: x == null ? COR.tinta : `url(#${id}-${tom}${tomDe(classeDe(x, q), q.length)})` }))));
    }
    const costa = [...tracos], fora = [], rot = s('g', { class: 'm-rotulos' });
    // rótulos: cada nome testa muitos lugares em volta do ponto (ou dentro da área) e fica no que menos cobre caminho,
    // divisa, ponto e outro nome. Longe do ponto, ou com outro ponto colado, um fio liga o nome ao ponto dele.
    const presos = grade ? [] : [...(def.semEscala ? [] : [[W - (cel ? 130 : 150), H - M.b - (cel ? 44 : 40), W, H - M.b]])];
    const porPor = [], pontos = [], aneis = [], rodas = [];
    // dois pontos quase no mesmo lugar: cada um cede uns poucos pixels, na linha que liga os dois, até ficarem lado a lado
    const soltos = cam.filter(c => c.tinta !== 'tinta' && c.feicoes?.length < 60).flatMap(c => c.feicoes.filter(f => f.g?.type === 'Point').map(f => [X(f.g.coordinates[0]), Y(f.g.coordinates[1])]));
    const separar = (x, y) => {
      let perto = null, menor = 2 * rPonto + 2;
      for (const [u, v] of soltos) { const d = Math.hypot(u - x, v - y); if (d > 1 && d < menor) { menor = d; perto = [u, v]; } }
      const k = perto ? (2 * rPonto + 2 - menor) / 2 / menor : 0;
      return perto ? [x + (x - perto[0]) * k, y + (y - perto[1]) * k] : [x, y];
    };
    const larg = txt => txt.length * corpo * .53, letra = txt => /^[A-Z]$/.test(txt) ? 2 : 0; // a letra da área é maior e pede respiro
    // a mesma coisa impressa em duas camadas ganha um nome só
    const rotulo = (txt, x, y, area, anel) => { if (!porPor.some(o => o.nome === txt && Math.hypot(o.x - x, o.y - y) < 6)) porPor.push({ nome: txt, txt, x, y, area, anel }); };
    // comprimento do pedaço do traço que passa por dentro da caixa (Liang-Barsky)
    const corta = ([x0, y0, x1, y1], q) => {
      let a = 0, b = 1; const dx = x1 - x0, dy = y1 - y0;
      for (const [p, r] of [[-dx, x0 - q[0]], [dx, q[2] - x0], [-dy, y0 - q[1]], [dy, q[3] - y0]]) { if (!p) { if (r < 0) return 0; } else if (p < 0) a = Math.max(a, r / p); else b = Math.min(b, r / p); }
      return b > a ? (b - a) * Math.hypot(dx, dy) : 0;
    };
    const batem = (q, o, f = 0) => q[0] < o[2] + f && q[2] > o[0] - f && q[1] < o[3] + f && q[3] > o[1] - f;
    const folgado = (q, f) => f ? [q[0] - f, q[1] - f, q[2] + f, q[3] + f] : q;
    const longe = (q, x, y) => Math.hypot(Math.max(q[0] - x, 0, x - q[2]), Math.max(q[1] - y, 0, y - q[3]));
    const noAnel = (x, y, anel) => { let d = false; for (let i = 0, k = anel.length - 1; i < anel.length; k = i++) { const [a, b] = anel[i], [c, e] = anel[k]; if ((b > y) !== (e > y) && x < ((c - a) * (y - b)) / (e - b) + a) d = !d; } return d; };
    const candidatos = r => {
      const { txt, x, y, area } = r, m = txt.lastIndexOf(' ', Math.max(txt.indexOf(' '), txt.length * .65)), v = [];
      for (const linhas of m > 0 ? [[txt], [txt.slice(0, m), txt.slice(m + 1)]] : [[txt]]) {
        const w = Math.max(...linhas.map(larg)) + 2 * letra(txt), a = corpo * linhas.length * .98 + letra(txt);
        const por = (cx, cy, anc, extra) => v.push({ linhas, anc, extra, q: [cx - w / 2, cy - a / 2, cx + w / 2, cy + a / 2] });
        if (area) for (const i of letra(txt) ? [-4, -3.5, -3, -2.5, -2, -1.5, -1, -.5, 0, .5, 1, 1.5, 2, 2.5, 3, 3.5, 4] : [-4, -3, -2, -1, 0, 1, 2, 3, 4]) for (const k of [-2.6, -2, -1.5, -1, 0, 1, 1.5, 2, 2.6]) por(x + i * area[0] * .1, y + k * area[1] * .16, 'middle', Math.hypot(i, k) * (txt.length < 2 ? 5 : 3) + (linhas.length > 1 ? 3 : 0));
        else for (const f of [0, 9, 18, 28, 40, 54, 70]) {
          const dx = rPonto + 4 + f + w / 2, dy = rPonto + 2 + f + a / 2, e = f * 1.7 + (linhas.length > 1 ? 3 : 0);
          por(x + dx, y, 'start', e); por(x - dx, y, 'end', e + 1); por(x, y - dy - (/[çgjpqy]/.test(txt) ? 4 : 0), 'middle', e + 2); por(x, y + dy, 'middle', e + 2);
          for (const sx of [1, -1]) for (const sy of [-1, 1]) {
            por(x + sx * (w / 2 + 6 + f * .7), y + sy * (a / 2 + 7 + f * .7), sx > 0 ? 'start' : 'end', e + 4);
            por(x + sx * w * .3, y + sy * dy - (sy < 0 && /[çgjpqy]/.test(txt) ? 4 : 0), 'middle', e + 3);
            if (f) por(x + sx * dx, y + sy * f * .5, sx > 0 ? 'start' : 'end', e + 3);
          }
        }
      }
      for (const c of v) {
        const { q } = c;
        c.custo = c.extra;
        if (q[0] < M.l + 5 || q[2] > W - M.r - 5 || q[1] < M.t + 4 || q[3] > H - M.b - 4) c.custo += 900;
        for (const o of presos) if (batem(q, o)) c.custo += 700;
        for (const [px, py, pr] of pontos) if ((px !== x || py !== y) && batem(q, [px - pr, py - pr, px + pr, py + pr], area && letra(txt) ? 3 : 0)) c.custo += pontos.length < 40 ? 400 : 14;
        // o nome da área mora dentro dela; número é estreito, então atravessar um traço custa mais
        for (const t of tracos) c.custo += corta(t, folgado(q, t[5] || (txt.length < 3 ? 3 : 0))) * t[4] * (letra(txt) ? 22 : area ? 2.6 : txt.length < 3 ? 12 : 1);
        if (area && !noAnel((q[0] + q[2]) / 2, (q[1] + q[3]) / 2, r.anel)) c.custo += 600;
        if (!area) {
          const d = longe(q, x, y);
          c.fio = d > 17 ? [x, y, Math.min(Math.max(x, q[0] + 4), q[2] - 4), Math.min(Math.max(y, q[1] + 3), q[3] - 3)] : null;
          // o número não pode parecer da região vizinha, nem ter um toco deitado que se lê como sinal de menos
          if (txt.length < 3) {
            const cx = (q[0] + q[2]) / 2, cy = (q[1] + q[3]) / 2;
            if (aneis.some(a => noAnel(cx, cy, a) && !noAnel(x, y, a))) c.custo += 200;
            if (c.fio && Math.abs(cy - y) < 9) c.custo += 60;
            // ponto na beira de um alcance: o número perto do meio viraria nome do alcance
            if (rodas.some(([u, v, raio]) => Math.hypot(x - u, y - v) > raio * .6 && Math.hypot(cx - u, cy - v) < raio * .6)) c.custo += 90;
            if (d > 26) c.custo += (d - 26) * 4;
            if (porPor.some(o => o.area && letra(o.txt)) && aneis.some(a => noAnel(x, y, a) && !noAnel(cx, cy, a))) c.custo += pontos.some(([u, v]) => { const g = Math.hypot(u - x, v - y); return g > 1 && g < 22; }) ? 6 : 30;
            // em cima ou embaixo de um par, o número fica na coluna do seu ponto, não na do vizinho
            if (Math.abs(cy - y) > rPonto && pontos.some(([u, v]) => { const g = Math.hypot(u - x, v - y); return g > 1 && g < 24 && Math.abs(cx - u) < Math.abs(cx - x) + 7; })) c.custo += 45;
            // em pontos colados, cada número fica do lado do seu ponto
            for (const [u, v] of pontos) { const d = Math.hypot(u - x, v - y); if (d > 1 && d < 22 && ((cx - x) * (u - x) + (cy - y) * (v - y)) / d / Math.hypot(cx - x, cy - y) > -.3) c.custo += ((cx - x) * (u - x) + (cy - y) * (v - y)) / d / Math.hypot(cx - x, cy - y) > .2 ? 70 : 28; }
          }
          if (c.fio) for (const [px, py] of pontos) if ((px !== x || py !== y) && corta(c.fio, folgado([px, py, px, py], txt.length < 3 ? 11 : 7))) c.custo += txt.length < 3 ? 45 : 25;
          for (const o of porPor) if (o !== r && !o.area && longe(q, o.x, o.y) < d + (txt.length < 3 ? 9 : 5)) { c.custo += txt.length < 3 && !(c.fio && longe(q, o.x, o.y) > rPonto + 7) ? 50 : 16; break; }
          // ao lado de outro ponto, na mesma altura, o número se lê como dele
          if (txt.length < 3) for (const [u, v] of pontos) if ((u !== x || v !== y) && Math.abs((q[1] + q[3]) / 2 - v) < 8 && longe(q, u, v) < rPonto + 9 && longe(q, u, v) < d + 6) { c.custo += 30; break; }
        }
      }
      return v.sort((p, q) => p.custo - q.custo).slice(0, 160);
    };
    // dois números lado a lado, na mesma altura, viram um só: 2 e 7 se leem 27
    const seLeemJuntos = (q, o) => Math.abs(q[1] + q[3] - o[1] - o[3]) < 12 && batem([q[0] - 13, q[1], q[2] + 13, q[3]], o);
    const arrumar = () => {
      for (const r of porPor) { r.v = candidatos(r); r.c = null; }
      // nas primeiras passadas o número ignora as letras das áreas, e são elas que procuram outro canto
      // várias passadas: quem chegou primeiro pode ceder o lugar quando os vizinhos se acertam
      // com letras nas áreas, os pontos escolhem primeiro: a letra tem muito mais lugar para onde ir
      const vez = porPor.some(r => r.area && letra(r.txt)) ? [...porPor].sort((a, b) => !!a.area - !!b.area) : porPor;
      for (let n = 0; n < 8; n++) for (const r of vez) {
        let melhor = null, menor = Infinity;
        for (const c of r.v) { let k = c.custo; if (k >= menor) break; for (const o of porPor) if (o !== r && o.c && !(n < 4 && r.numero && letra(o.txt))) k += (r.numero && o.numero && seLeemJuntos(c.q, o.c.q) ? 45 : 0) + (batem(c.q, o.c.q, r.numero && o.numero ? 7 : r.numero && letra(o.txt) || o.numero && letra(r.txt) ? 6 : 3) ? 120 + 60 * n : 0) + (c.fio && corta(c.fio, folgado(o.c.q, r.numero ? 4 : 1)) ? 70 : 0) + (o.c.fio && corta(o.c.fio, folgado(c.q, o.numero ? 4 : 1)) ? 70 : 0); if (k < menor) { menor = k; melhor = c; } }
        r.c = melhor; r.custo = menor;
      }
    };
    // primeiro com os nomes escritos no mapa; se algum só cabe em cima da costa, de uma divisa, de um ponto ou de outro
    // nome, os pontos viram números (e, se ainda faltar lugar, as áreas viram letras), com a lista logo abaixo da folha
    const chaves = [];
    const porRotulos = () => {
      const ps = porPor.filter(r => !r.area), as = porPor.filter(r => r.area), passos = [() => {}];
      const marcar = (l, sinal) => () => { const m = new Map(); for (const r of l) { if (!m.has(r.nome)) { m.set(r.nome, sinal(m.size)); chaves.push([sinal(m.size - 1), r.nome]); } r.txt = m.get(r.nome); r.numero = !letra(r.txt); } };
      const cheio = grupo => grupo.length > 4 && grupo.some(r => r.custo - r.c.extra > (r.area ? 30 : 16) || (cel && r.c.fio && longe(r.c.q, r.x, r.y) > 40));
      if (ps.length > 4) passos.push(marcar(ps, i => String(i + 1)));
      if (as.length > 3) passos.push(marcar(as, i => ps.length > 4 ? String.fromCharCode(65 + i) : String(i + 1)));
      modo = Math.min(modo, passos.length - 1);
      for (let i = 0; i < passos.length; i++) {
        passos[i]();
        if (i < modo) continue;
        arrumar();
        if (i === passos.length - 1 || !(i === 1 && ps.length > 4 ? as.length > 3 && as.some(r => r.custo - r.c.extra > 16) : cheio(porPor))) { modo = i; break; }
      }
      const postos = [];
      for (const { txt, x, y, area, c } of porPor) {
        if (!c || postos.some(o => batem(c.q, o, -2))) continue; // sem lugar: o nome continua na tabela do mapa
        postos.push(c.q);
        const { q, linhas, anc } = c, tx0 = anc === 'start' ? q[0] : anc === 'end' ? q[2] : (q[0] + q[2]) / 2;
        const colado = !area && pontos.some(p => p[2] > 4 && (p[0] !== x || p[1] !== y) && Math.hypot(p[0] - x, p[1] - y) < 26), d = longe(q, x, y);
        if (!area && (d > 17 || (colado && d > (txt.length > 2 ? 9 : 6) && (txt.length > 2 || aneis.some(a => noAnel(x, y, a) && !noAnel((q[0] + q[2]) / 2, (q[1] + q[3]) / 2, a)))))) {
          // o fio sai da beirada do símbolo, para não riscar o desenho dele
          const fx = Math.min(Math.max(x, q[0] + 4), q[2] - 4), fy = Math.min(Math.max(y, q[1] + 3), q[3] - 3), t = Math.min(.9, Math.min(8, rPonto + 1.5) / Math.hypot(fx - x, fy - y));
          rot.append(s('path', { d: `M${(x + (fx - x) * t).toFixed(1)} ${(y + (fy - y) * t).toFixed(1)}L${fx.toFixed(1)} ${fy.toFixed(1)}`, class: 'm-fio' }));
        }
        linhas.forEach((l, i) => rot.append(s('text', { x: tx0, y: q[1] + letra(l) * .8 + corpo * (i * .98 + .82), 'text-anchor': anc, class: /^[A-Z]$/.test(l) ? 'm-letra' : null }, l)));
      }
    };
    cam.forEach((c, k) => {
      const gc = s('g', { class: 'm-camada', 'data-camada': k, filter: (c.feicoes || []).some(f => /Polygon/.test(f.g?.type)) && c.feicoes.length < 80 ? `url(#${id}-goiva)` : null });
      gc.style.setProperty('--k', k);
      const tem = c.coluna && c.feicoes.some(f => typeof f.v === 'number');
      const q = tem ? c.cortes ? comMaximo(c.cortes, c.feicoes) : quebras(c.feicoes.map(f => f.v), op.esquema || c.esquema || def.esquema, op.classes || c.classes || def.classes) : null;
      if (!c.grade) c._q = q;
      let n = 0;
      for (const f of c.feicoes || []) {
        const cs = [...coords(f.g)];
        if (cs.length && !cs.some(dentro)) { n++; continue; }
        for (const p of partes(f.g)) {
          if (/Point/.test(p.type)) (p.type === 'Point' ? [p.coordinates] : p.coordinates).forEach(([x, y]) => {
            // um X (o posto) no mesmo lugar de outro símbolo: o X fica no ponto exato, que é o centro do alcance, e o outro
            // símbolo encosta ao lado, para os dois aparecerem inteiros
            const ehX = c.tinta === 'tinta', outros = cam.filter(o => o !== c && (o.tinta === 'tinta') !== ehX && o.feicoes?.length < 60).flatMap(o => o.feicoes.filter(v => v.g?.type === 'Point').map(v => [X(v.g.coordinates[0]), Y(v.g.coordinates[1])]));
            let px = X(x), py = Y(y);
            const vizinho = outros.find(([u, v]) => Math.hypot(u - px, v - py) < 21), raio = c.feicoes.length > 60 ? 4 : ehX && vizinho ? 6 : rPonto;
            if (vizinho && !ehX) { const d = Math.hypot(px - vizinho[0], py - vizinho[1]), a0 = d > 5 ? Math.atan2(py - vizinho[1], px - vizinho[0]) : .5;
              // gira em volta do X até achar um lado livre dos outros pontos
              const demais = cam.filter(o => o.feicoes?.length < 60).flatMap(o => o.feicoes.filter(v => v.g?.type === 'Point').map(v => [X(v.g.coordinates[0]), Y(v.g.coordinates[1])])).filter(([u, v]) => Math.hypot(u - px, v - py) > 1 && Math.hypot(u - vizinho[0], v - vizinho[1]) > 1);
              const lugar = k => [vizinho[0] + 21 * Math.cos(k), vizinho[1] + 21 * Math.sin(k)];
              // nota de cada lado: longe dos outros pontos, perto de onde ele está de verdade, sem encostar na costa nem ir parar do outro lado dela
              const nota = giro => {
                const [u, v] = lugar(a0 + giro), vao = Math.min(27, ...[...demais, ...pontos].filter(([m, n]) => m !== vizinho[0] || n !== vizinho[1]).map(([m, n]) => Math.hypot(u - m, v - n)));
                const encosta = costa.some(t => corta(t, [u - 9, v - 9, u + 9, v + 9])), passa = [.3, .5, .7, .9].some(f => { const m = vizinho[0] + (u - vizinho[0]) * f, n = vizinho[1] + (v - vizinho[1]) * f; return costa.some(t => corta(t, [m - 3, n - 3, m + 3, n + 3])); });
                return vao * 1.5 - Math.abs(giro) * 5 - (encosta ? 6 : 0) - (passa ? 40 : 0) - (vao < 21 ? 40 : 0);
              };
              const a = a0 + [0, .4, -.4, .8, -.8, 1.2, -1.2, 1.6, -1.6, 2, -2, 2.5, -2.5, 3.1].map(k => [nota(k), k]).sort((m, n) => n[0] - m[0])[0][1];
              px = vizinho[0] + 21 * Math.cos(a); py = vizinho[1] + 21 * Math.sin(a); }
            else if (!ehX && c.feicoes.length < 60) [px, py] = separar(px, py);
            pontos.push([px, py, raio]);
            const claro = filete(c.tinta, px, py, raio); if (claro) gc.insertBefore(claro, gc.firstChild); // todos os filetes antes dos símbolos: um ponto não recorta o vizinho
            gc.append(simbolo(c.tinta, px, py, raio, tem ? (typeof f.v === 'number' ? RAMPA[tomDe(classeDe(f.v, q), q.length)] : '#fbf5e8') : null));
            if (f.n && c.feicoes.length <= 14 && c.rotulos !== false) rotulo(tx(f.n), px, py);
          });
          else if (/Line/.test(p.type)) riscar(p, 1.1), gc.append(s('path', { d: d(p), class: 'm-linha-fundo' }), s('path', { d: d(p), class: `m-linha t-${c.tinta}`, stroke: COR[c.tinta] }));
          else {
            riscar(p, c.feicoes.length > 1 ? .8 : .25);
            if (p.type === 'Polygon' && p.coordinates[0].length > 24 && c.feicoes.length > 1 && c.feicoes.length < 20) { const v = p.coordinates[0].map(([x, y]) => [X(x), Y(y)]), m = k => (Math.min(...v.map(q => q[k])) + Math.max(...v.map(q => q[k]))) / 2; rodas.push([m(0), m(1), Math.max(...v.map(q => q[0])) - m(0)]); }
            if (c.feicoes.length > 1 && p.type === 'Polygon' && !c.feicoes.some(v => v.g?.type !== 'Polygon' || v.g.coordinates[0].length > 40)) aneis.push(p.coordinates[0].map(([x, y]) => [X(x), Y(y)]));
            const vazio = tem && typeof f.v !== 'number';
            gc.append(s('path', { d: d(p), class: 'm-area', 'fill-rule': 'evenodd', fill: vazio ? '#fbf5e8' : `url(#${id}-${tem ? `r${tomDe(classeDe(f.v, q), q.length)}` : c.tinta})` }));
            if (f.n && c.feicoes.length <= 14 && c.rotulos !== false) { const b = limites([{ feicoes: [f] }]); rotulo(tx(f.n), X((b[0] + b[2]) / 2), Y((b[1] + b[3]) / 2), [(b[2] - b[0]) * kx * e, (b[3] - b[1]) * e], (p.type === 'Polygon' ? p.coordinates[0] : p.coordinates[0][0]).map(([x, y]) => [X(x), Y(y)])); }
          }
        }
      }
      if (n) fora.push([c, n]);
      g.append(gc);
    });
    // a rosa fica no alto, à direita; se a costa ou um ponto passar por ali, vai para o outro canto livre
    const rr = W < 380 ? 20 : 24, ry = M.t + rr + 9, lados = [W - M.r - rr - 9, M.l + rr + 9], caixa = x => [x - rr - 5, ry - rr - 5, x + rr + 5, ry + rr + 5];
    const rx = lados.find(x => !costa.some(t => corta(t, caixa(x))) && !pontos.some(([u, v, p]) => batem(caixa(x), [u - p, v - p, u + p, v + p]))) ?? lados[0];
    if (!grade) presos.push(caixa(rx));
    porRotulos();
    // escala: comprimento redondo perto de um quinto da folha
    const mPorPx = grade ? 0 : metros ? 1 / e : 111320 / e;
    const esc = s('g', { class: 'm-escala' });
    if (mPorPx && !def.semEscala) {
      let c = passoBonito(mPorPx * (cel ? 46 : 70)); const lar = c / mPorPx, texto = c >= 1000 ? `${num(c / 1000, 0)} km` : `${num(c, 0)} m`, placa = Math.max(lar + 16, texto.length * (cel ? 9 : 8.4) + 14), meio = W - M.r - 6 - placa / 2;
      esc.append(s('rect', { x: meio - placa / 2, y: H - M.b - (cel ? 42 : 38), width: placa, height: cel ? 36 : 32, class: 'm-placa' }), s('path', { d: `M${meio - lar / 2} ${H - M.b - 16}v6h${lar}v-6` }), s('text', { x: meio, y: H - M.b - (cel ? 22 : 17), 'text-anchor': 'middle' }, texto));
    }
    const norte = grade ? null : s('g', { class: 'm-norte', transform: `translate(${rx} ${ry})${W < 380 ? ' scale(.84)' : ''}` }, s('circle', { r: 20, class: 'm-placa' }), s('path', { d: 'M0-19L6 0L0-4L-6 0z' }), s('text', { y: 15, 'text-anchor': 'middle' }, 'N'));
    const resumo = cam.map(c => c.grade ? L(`grade de ${c.grade.length} por ${c.grade[0].length} pixels`, `grid of ${c.grade.length} by ${c.grade[0].length} pixels`) : `${tx(c.nome) || L('camada', 'layer')}: ${c.feicoes.length}`).join('; ');
    const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, class: cel ? `m-cel${corpo < 16 ? ' m-miudo' : ''}` : null, role: 'img', 'aria-label': `${tx(def.titulo) || L('Mapa', 'Map')}. ${resumo || L('ainda sem camadas', 'no layers yet')}` },
      padroes(id), s('clipPath', { id: `${id}-c` }, s('rect', { x: M.l, y: M.t, width: w, height: a })),
      s('pattern', { id: `${id}-ondas`, width: 58, height: 44, patternUnits: 'userSpaceOnUse' }, s('path', { d: 'M6 16q7-8 15 0q-4-2-6 1M35 38q7-8 15 0q-4-2-6 1', class: 'm-ondinha' })),
      s('rect', { x: M.l, y: M.t, width: w, height: a, class: `m-fundo ${metros || grade || def.fundo === 'papel' ? 'm-papel' : ''}` }), metros || grade || def.fundo === 'papel' ? null : s('rect', { x: M.l, y: M.t, width: w, height: a, fill: `url(#${id}-ondas)` }), g, gr, rot, s('rect', { x: M.l, y: M.t, width: w, height: a, class: 'm-borda', filter: `url(#${id}-goiva)` }), norte, esc);
    if (def.aoClicar) { svg.classList.add('clicavel'); svg.addEventListener('click', ev => { const b = svg.getBoundingClientRect(); const [lo, la] = P.inv((ev.clientX - b.left) * W / b.width, (ev.clientY - b.top) * H / b.height); def.aoClicar(lo, la); }); }
    limpar(quadro).append(svg);
    P.svg = svg;
    limpar(chave).append(...chaves.map(([k, n]) => h('li', {}, h('b', { class: /[A-Z]/.test(k) ? 'm-letra' : null }, k), n)));
    chave.hidden = !chaves.length;

    limpar(avisos).append(...fora.map(([c, n]) => h('p', { class: 'mapa-fora' }, h('b', {}, L('Fora da folha: ', 'Off the sheet: ')), L(`${n} ${n === 1 ? 'forma' : 'formas'} de “${tx(c.nome) || 'camada'}” ${n === 1 ? 'caiu' : 'caíram'} longe daqui. Confira a ordem e a unidade das coordenadas.`, `${n} ${n === 1 ? 'shape' : 'shapes'} from “${tx(c.nome) || 'layer'}” landed far from here. Check the order and unit of the coordinates.`))));
    limpar(legenda).append(def.semLegenda ? null : h('ul', {}, cam.map(c => {
      const q = c.grade ? c.grade && grade._q : c._q;
      const amostra = (fill, extra) => s('svg', { viewBox: '0 0 34 22', 'aria-hidden': 'true' }, extra || s('rect', { x: 1.5, y: 1.5, width: 31, height: 19, fill, stroke: COR.tinta, 'stroke-width': 2.4 }));
      if (q?.length) {
        const ponto = !c.grade && /Point/.test(c.feicoes[0]?.g?.type || ''), vs = c.grade ? c.grade.flat() : c.feicoes.map(f => f.v); const min = Math.min(...vs.filter(x => typeof x === 'number'));
        return h('li', { class: 'leg-classes' }, h('b', {}, tx(c.nome) || c.coluna || L('Valores', 'Values')), h('span', { class: 'leg-faixas' }, q.map((b, i) => h('span', {}, amostra(`url(#${id}-${c.grade ? tom : 'r'}${tomDe(i, q.length)})`, ponto ? simbolo(c.tinta, 17, 11, 8, RAMPA[tomDe(i, q.length)]) : null), `${num(i ? q[i - 1] : min)} ${L('a', 'to')} ${num(b)}`)), !c.grade && c.feicoes.some(f => typeof f.v !== 'number') ? h('span', {}, amostra('#fbf5e8', ponto ? simbolo(c.tinta, 17, 11, 8, '#fbf5e8') : null), L('sem dado', 'no data')) : null));
      }
      const t = c.feicoes[0]?.g?.type || '';
      return h('li', {}, amostra(`url(#${id}-${c.tinta})`, /Point/.test(t) ? simbolo(c.tinta, 17, 11, c.feicoes.length > 60 ? 4 : 8) : /Line/.test(t) ? s('g', {}, s('path', { d: 'M3 15L13 7L22 14L31 6', class: 'm-linha-fundo' }), s('path', { d: 'M3 15L13 7L22 14L31 6', class: `m-linha t-${c.tinta}`, stroke: COR[c.tinta] })) : null),
        tx(c.nome) || L(`Camada em ${NOME_TINTA[c.tinta][0]}`, `Layer in ${NOME_TINTA[c.tinta][1]}`));
    })), def.fonte ? h('p', { class: 'mapa-fonte' }, L('Fonte: ', 'Source: '), tx(def.fonte)) : null);
    // a mesma informação em tabela, para quem não vê o mapa
    const lin = cam.flatMap(c => (c.feicoes || []).slice(0, 40).map((f, i) => { const b = limites([{ feicoes: [f] }]) || [0, 0, 0, 0]; const c0 = metros ? `${num((b[0] + b[2]) / 2, 0)}; ${num((b[1] + b[3]) / 2, 0)}` : `${grau(+((b[1] + b[3]) / 2).toFixed(3), 'lat')}; ${grau(+((b[0] + b[2]) / 2).toFixed(3), 'lon')}`;
      return h('tr', {}, h('th', { scope: 'row' }, tx(f.n) || `${tx(c.nome) || L('camada', 'layer')} ${i + 1}`), h('td', {}, L(...(TIPOS[f.g.type] || ['forma', 'shape']))), h('td', {}, c0), c.coluna ? h('td', {}, typeof f.v === 'number' ? num(f.v) : f.v ?? L('sem dado', 'no data')) : h('td', {}, tx(c.nome) || '')); }));
    limpar(tabela).append(lin.length ? h('details', {}, h('summary', {}, L('Ver o mapa em tabela', 'See the map as a table')), h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': L('Mapa em tabela', 'Map as a table') }, h('table', { class: 'tab-dados' }, h('thead', {}, h('tr', {}, [L('O quê', 'What'), L('Tipo', 'Type'), metros ? L('Centro (x; y)', 'Centre (x; y)') : L('Centro (lat; lon)', 'Centre (lat; lon)'), L('Valor ou camada', 'Value or layer')].map(c => h('th', { scope: 'col' }, c)))), h('tbody', {}, lin)))) : null);
  }
  desenhar();
  return { el, desenhar, get proj() { return P; } };
}
