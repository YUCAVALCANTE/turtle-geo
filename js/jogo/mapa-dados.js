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
const W = 640;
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

function simbolo(t, x, y, r = 8) {
  const a = { fill: COR[t], stroke: COR.tinta, 'stroke-width': 2.4, 'stroke-linejoin': 'round' };
  if (t === 'urucum') return s('path', { d: `M${x} ${y - r - 2}l${r + 1} ${r + 2}l${-r - 1} ${r + 2}l${-r - 1} ${-r - 2}z`, ...a });
  if (t === 'sol' || t === 'areia') return s('rect', { x: x - r + 1, y: y - r + 1, width: 2 * r - 2, height: 2 * r - 2, ...a });
  if (t === 'mata') return s('path', { d: `M${x} ${y - r - 1}l${r + 1} ${2 * r}h${-2 * r - 2}z`, ...a });
  if (t === 'tinta') return s('path', { d: `M${x - r + 1} ${y - r + 1}l${2 * r - 2} ${2 * r - 2}m0 ${-2 * r + 2}l${-2 * r + 2} ${2 * r - 2}`, stroke: COR.tinta, 'stroke-width': 4.5, 'stroke-linecap': 'round' });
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
  const quadro = h('div', { class: 'mapa-quadro' }), legenda = h('div', { class: 'mapa-legenda' }), avisos = h('div', { class: 'mapa-avisos' }), tabela = h('div', { class: 'mapa-tabela' });
  const el = h('figure', { class: `mapa-dados ${def.classe || ''}` }, def.titulo ? h('figcaption', {}, tx(def.titulo)) : null, quadro, avisos, legenda, tabela);
  let P = null;

  function desenhar(novas, op = {}) {
    // a prensa bate só quando a bancada abre ou o código roda; arrastar um controle não pode piscar o mapa
    el.classList.toggle('sem-prensa', el.isConnected && !op.prensa);
    const cam = (novas || def.camadas || []).filter(c => c.visivel !== false);
    const base = typeof def.base === 'string' ? BASES[def.base] || [] : def.base || [];
    const metros = (def.unidade || (cam.length && cam.every(c => c.unidade === 'metros') ? 'metros' : 'graus')) === 'metros';
    const grade = cam.find(c => c.grade);
    // no celular e nas missões as letras são maiores e pedem margem maior; a imagem de satélite ocupa a folha inteira
    const corpo = /mapa-missao/.test(def.classe || '') || matchMedia('(max-width: 900px)').matches ? 23 : 17;
    const cheia = grade && !def.janela;
    const M = cheia ? { l: 12, r: 12, t: 12, b: 12 } : { l: corpo === 23 ? 74 : 54, r: 12, t: 12, b: 30 };
    const H = cheia ? Math.min(560, 24 + ((W - 24) * grade.grade.length) / grade.grade[0].length) : 440;
    const tom = grade && grade.tinta !== 'urucum' ? 'v' : 'r';
    let j = op.janela || def.janela || null;
    if (!metros && def.unidade !== 'metros' && j == null) { const b = limites(def.focar && cam.length ? cam : [...base, ...cam]); j = b ? folga(b) : [-74, -34, -34, 6]; }
    if (metros && (j == null || (def.unidade !== 'metros' && def.janela))) { const b = limites(cam); j = b ? folga(b) : [0, 0, 1000, 700]; }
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

    // grade de coordenadas
    const gr = s('g', { class: 'm-grade' });
    if (!grade) {
      const px = passoBonito((j[2] - j[0]) / 5), py = passoBonito((j[3] - j[1]) / 4);
      for (let x = Math.ceil(j[0] / px) * px; x <= j[2]; x += px) gr.append(s('path', { d: `M${X(x)} ${M.t}V${H - M.b}` }), s('text', { x: Math.min(X(x), W - M.r - 18), y: H - 10, 'text-anchor': 'middle' }, metros ? num(x, 0) : grau(+x.toFixed(6), 'lon')));
      for (let y = Math.ceil(j[1] / py) * py; y <= j[3]; y += py) gr.append(s('path', { d: `M${M.l} ${Y(y)}H${W - M.r}` }), s('text', { x: M.l - 6, y: Y(y) + 4, 'text-anchor': 'end' }, metros ? num(y, 0) : grau(+y.toFixed(6), 'lat')));
    }
    const g = s('g', { 'clip-path': `url(#${id}-c)` }), fundo = s('g', { class: 'm-fundos', filter: `url(#${id}-goiva)` });
    g.append(fundo);
    for (const c of base) for (const f of c.feicoes) for (const q of partes(f.g)) fundo.append(/Point/.test(q.type) ? simbolo('tinta', X(q.coordinates[0]), Y(q.coordinates[1]), 5) : s('path', { d: d(q), class: `m-praia m-${c.papel || 'terra'}` }), s('path', { d: d(q), class: `m-base m-${c.papel || 'terra'}` }));
    if (grade) {
      const v = grade.grade, nx = v[0].length, ny = v.length, lx = (j2 => (X(j2[2]) - X(j2[0])) / nx)(def.janela || [0, 0, nx, ny]), todos = v.flat().filter(x => x != null);
      const q = quebras(todos, grade.esquema || 'iguais', new Set(todos).size <= 5 ? 5 : 5); grade._q = q;
      const [ox, oy] = def.janela ? [X(def.janela[0]), Y(def.janela[3])] : [X(0), Y(ny)];
      const ly = def.janela ? (Y(def.janela[1]) - Y(def.janela[3])) / ny : lx;
      v.forEach((lin, i) => lin.forEach((x, k) => g.append(s('rect', { x: ox + k * lx, y: oy + i * ly, width: lx + .4, height: ly + .4, class: 'm-pixel', fill: x == null ? COR.tinta : `url(#${id}-${tom}${tomDe(classeDe(x, q), q.length)})` }))));
    }
    const fora = [], rot = s('g', { class: 'm-rotulos' });
    // rótulos sem trombada: cada nome procura um lado livre do ponto; o nome comprido numa área quebra em duas linhas
    const ocupados = grade ? [] : [[W - M.r - 50, M.t, W, M.t + 62], ...(def.semEscala ? [] : [[W - 170, H - M.b - 36, W, H - M.b]])], porPor = [];
    const larg = txt => txt.length * corpo * .52;
    const livre = q => q[0] >= M.l + 2 && q[2] <= W - M.r - 2 && q[1] >= M.t && q[3] <= H - M.b && !ocupados.some(o => q[0] < o[2] && q[2] > o[0] && q[1] < o[3] && q[3] > o[1]);
    const rotulo = (txt, x, y, area) => porPor.push([txt, x, y, area]);
    const porRotulos = () => {
      for (const [, x, y, area] of porPor) if (!area) ocupados.push([x - 7, y - 7, x + 7, y + 7]);
      for (const [txt, x, y, area] of porPor) {
        const m = txt.lastIndexOf(' ', Math.max(txt.indexOf(' '), txt.length * .65)), duas = m > 0 ? [txt.slice(0, m), txt.slice(m + 1)] : null;
        const jeitos = area ? [larg(txt) > area - 14 && duas ? duas : [txt]] : [[txt], ...(duas ? [duas] : [])];
        const lados = jeitos.flatMap(linhas => {
          const w = Math.max(...linhas.map(larg)), a = corpo * linhas.length, sobe = a / 2 + 9;
          return (area ? [0, corpo * .8, -corpo * .8].map(d => [x, y + d, 'middle', x - w / 2]) : [[x + 13, y, 'start', x + 13], [x - 13, y, 'end', x - 13 - w], [x, y - sobe, 'middle', x - w / 2], ...(jeitos.length === 1 || linhas.length === 2 ? [[x, y + sobe, 'middle', x - w / 2]] : [])]).map(v => [...v, w, a, linhas]);
        });
        // nome longe do ponto dos outros, para não parecer que é de lá
        const perto = q => !area && porPor.some(o => (o[1] !== x || o[2] !== y) && q[0] < o[1] + 30 && q[2] > o[1] - 30 && q[1] < o[2] + 14 && q[3] > o[2] - 14);
        const caixa = ([, vy,, ini, w, a]) => [ini, vy - a / 2 + 1, ini + w, vy + a / 2 - 1];
        const v = lados.find(l => livre(caixa(l)) && !perto(caixa(l))) || lados.find(l => livre(caixa(l))) || (area ? lados[0] : null);
        if (!v) continue; // sem lugar: o nome continua na tabela do mapa
        const [,,, ini, w, a, linhas] = v;
        ocupados.push([ini, v[1] - a / 2, ini + w, v[1] + a / 2]);
        linhas.forEach((l, i) => rot.append(s('text', { x: v[0], y: v[1] - a / 2 + corpo * (i + .82), 'text-anchor': v[2] }, l)));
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
            gc.append(simbolo(c.tinta, X(x), Y(y), f.r || (c.feicoes.length > 60 ? 4 : 8)));
            if (f.n && c.feicoes.length <= 14 && c.rotulos !== false) rotulo(tx(f.n), X(x), Y(y));
          });
          else if (/Line/.test(p.type)) gc.append(s('path', { d: d(p), class: 'm-linha-fundo' }), s('path', { d: d(p), class: `m-linha t-${c.tinta}`, stroke: COR[c.tinta] }));
          else {
            const vazio = tem && typeof f.v !== 'number';
            gc.append(s('path', { d: d(p), class: `m-area${vazio ? ' m-vazia' : ''}`, 'fill-rule': 'evenodd', fill: vazio ? '#fbf5e8' : `url(#${id}-${tem ? `r${tomDe(classeDe(f.v, q), q.length)}` : c.tinta})` }));
            if (f.n && c.feicoes.length <= 14 && c.rotulos !== false) { const b = limites([{ feicoes: [f] }]); rotulo(tx(f.n), X((b[0] + b[2]) / 2), Y((b[1] + b[3]) / 2), (b[2] - b[0]) * kx * e); }
          }
        }
      }
      if (n) fora.push([c, n]);
      g.append(gc);
    });
    porRotulos();
    // escala: comprimento redondo perto de um quinto da folha
    const mPorPx = grade ? 0 : metros ? 1 / e : 111320 / e;
    const esc = s('g', { class: 'm-escala' });
    if (mPorPx && !def.semEscala) {
      let c = passoBonito(mPorPx * 70); const lar = c / mPorPx;
      esc.append(s('rect', { x: W - M.r - lar - 22, y: H - M.b - 34, width: lar + 16, height: 28, class: 'm-placa' }), s('path', { d: `M${W - M.r - lar - 14} ${H - M.b - 16}v6h${lar}v-6` }), s('text', { x: W - M.r - lar / 2 - 14, y: H - M.b - 17, 'text-anchor': 'middle' }, c >= 1000 ? `${num(c / 1000, 0)} km` : `${num(c, 0)} m`));
    }
    const norte = grade ? null : s('g', { class: 'm-norte', transform: `translate(${W - M.r - 26} ${M.t + 34})` }, s('circle', { r: 20, class: 'm-placa' }), s('path', { d: 'M0-15L6 9L0 4L-6 9z' }), s('text', { y: 19, 'text-anchor': 'middle' }, 'N'));
    const resumo = cam.map(c => c.grade ? L(`grade de ${c.grade.length} por ${c.grade[0].length} pixels`, `grid of ${c.grade.length} by ${c.grade[0].length} pixels`) : `${tx(c.nome) || L('camada', 'layer')}: ${c.feicoes.length}`).join('; ');
    const svg = s('svg', { viewBox: `0 0 ${W} ${H}`, role: 'img', 'aria-label': `${tx(def.titulo) || L('Mapa', 'Map')}. ${resumo || L('ainda sem camadas', 'no layers yet')}` },
      padroes(id), s('clipPath', { id: `${id}-c` }, s('rect', { x: M.l, y: M.t, width: w, height: a })),
      s('pattern', { id: `${id}-ondas`, width: 58, height: 44, patternUnits: 'userSpaceOnUse' }, s('path', { d: 'M6 16q7-8 15 0q-4-2-6 1M35 38q7-8 15 0q-4-2-6 1', class: 'm-ondinha' })),
      s('rect', { x: M.l, y: M.t, width: w, height: a, class: `m-fundo ${metros || grade || def.fundo === 'papel' ? 'm-papel' : ''}` }), metros || grade || def.fundo === 'papel' ? null : s('rect', { x: M.l, y: M.t, width: w, height: a, fill: `url(#${id}-ondas)` }), g, gr, rot, s('rect', { x: M.l, y: M.t, width: w, height: a, class: 'm-borda', filter: `url(#${id}-goiva)` }), norte, esc);
    if (def.aoClicar) { svg.classList.add('clicavel'); svg.addEventListener('click', ev => { const b = svg.getBoundingClientRect(); const [lo, la] = P.inv((ev.clientX - b.left) * W / b.width, (ev.clientY - b.top) * H / b.height); def.aoClicar(lo, la); }); }
    limpar(quadro).append(svg);
    P.svg = svg;

    limpar(avisos).append(...fora.map(([c, n]) => h('p', { class: 'mapa-fora' }, h('b', {}, L('Fora da folha: ', 'Off the sheet: ')), L(`${n} ${n === 1 ? 'forma' : 'formas'} de “${tx(c.nome) || 'camada'}” ${n === 1 ? 'caiu' : 'caíram'} longe daqui. Confira a ordem e a unidade das coordenadas.`, `${n} ${n === 1 ? 'shape' : 'shapes'} from “${tx(c.nome) || 'layer'}” landed far from here. Check the order and unit of the coordinates.`))));
    limpar(legenda).append(def.semLegenda ? null : h('ul', {}, cam.map(c => {
      const q = c.grade ? c.grade && grade._q : c._q;
      const amostra = (fill, extra) => s('svg', { viewBox: '0 0 34 22', 'aria-hidden': 'true' }, extra || s('rect', { x: 1.5, y: 1.5, width: 31, height: 19, fill, stroke: COR.tinta, 'stroke-width': 2.4 }));
      if (q?.length) {
        const vs = c.grade ? c.grade.flat() : c.feicoes.map(f => f.v); const min = Math.min(...vs.filter(x => typeof x === 'number'));
        return h('li', { class: 'leg-classes' }, h('b', {}, tx(c.nome) || c.coluna || L('Valores', 'Values')), h('span', { class: 'leg-faixas' }, q.map((b, i) => h('span', {}, amostra(`url(#${id}-${c.grade ? tom : 'r'}${tomDe(i, q.length)})`), `${num(i ? q[i - 1] : min)} ${L('a', 'to')} ${num(b)}`)), !c.grade && c.feicoes.some(f => typeof f.v !== 'number') ? h('span', {}, amostra('#fbf5e8'), L('sem dado', 'no data')) : null));
      }
      const t = c.feicoes[0]?.g?.type || '';
      return h('li', {}, amostra(`url(#${id}-${c.tinta})`, /Point/.test(t) ? simbolo(c.tinta, 17, 11, 8) : /Line/.test(t) ? s('g', {}, s('path', { d: 'M3 15L13 7L22 14L31 6', class: 'm-linha-fundo' }), s('path', { d: 'M3 15L13 7L22 14L31 6', class: `m-linha t-${c.tinta}`, stroke: COR[c.tinta] })) : null),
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
