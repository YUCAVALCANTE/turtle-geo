// Turtle.geo: as bancadas (missões sem código). Cada uma devolve { el, conf, ret, pronta() }:
// - conf e ret: o botão de conferir e a explicação; a lição põe os dois na faixa de baixo, sempre à vista.
// - pronta(): a meta foi cumprida; ctx.aoMeta() é chamado na primeira vez; ctx.aoErro(detalhe) a cada tentativa errada.
// Nada exige arrastar: todo controle é botão, campo, lista ou controle deslizante nativo, e todo mapa tem texto equivalente.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, anunciar, limpar, rico, tabelaDados } from './ui.js';
import { som } from './audio.js';
import { fmt, haversine, menorCaminho, cruzaSozinha } from './logica.js';
import { mapaDados, grau } from './mapa-dados.js';

const f = (x, c = 0) => fmt(x, c, getLang());
let serial = 0;
const espera = ms => new Promise(r => setTimeout(r, document.documentElement.classList.contains('sem-movimento') ? 0 : ms));
const ponto = (lon, lat, n) => ({ g: { type: 'Point', coordinates: [lon, lat] }, n: n ?? null, v: null });
const aviso = (ret, ok, ...txt) => limpar(ret).append(txt.map(x => x instanceof Node ? x : rico(x, 'p', { class: ok ? 'ok' : null })));

function tabela(def) { return { el: h('div', { class: 'bancada-tabela' }, tabelaDados(def)), pronta: () => true }; }

// Fincar o pino numa latitude e longitude: botões de passo, campos ou clique no mapa.
function pino(def, ctx) {
  const id = `pn${++serial}`;
  let k = 0, feita = false;
  let [lat, lon] = def.inicial;
  const passo = def.passo || 1, fincados = [];
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const alvo = () => def.alvos[k];
  const arred = v => Math.round(v / passo) * passo;
  const camadas = () => [{ tinta: 'mata', nome: { pt: 'Pinos fincados', en: 'Placed pins' }, feicoes: fincados }, ...(feita ? [] : [{ tinta: 'urucum', nome: { pt: 'Seu pino', en: 'Your pin' }, feicoes: [ponto(lon, lat)] }])].filter(c => c.feicoes.length);
  const mapa = mapaDados({ ...def.mapa, camadas: camadas(), aoClicar: (lo, la) => { if (feita) return; lat = arred(la); lon = arred(lo); som('mover'); atualizar(); } });
  // a rosa dos ventos é o controle: cada ponta anda um passo naquela direção
  const muda = (dLat, dLon) => { lat = Math.max(-90, Math.min(90, +(lat + dLat).toFixed(6))); lon = Math.max(-180, Math.min(180, +(lon + dLon).toFixed(6))); som('mover'); atualizar(); };
  const rosa = h('div', { class: 'rosa', role: 'group', 'aria-label': L('Rosa dos ventos: mover o pino', 'Compass rose: move the pin') },
    [['n', 'N', 'N', 1, 0, L('Subir para o norte', 'Move north')], ['o', 'O', 'W', 0, -1, L('Ir para o oeste', 'Move west')], ['l', 'L', 'E', 0, 1, L('Ir para o leste', 'Move east')], ['s', 'S', 'S', -1, 0, L('Descer para o sul', 'Move south')]]
      .map(([c, pt, en, a, b, rot]) => h('button', { type: 'button', class: `rosa-p rosa-${c}`, 'aria-label': `${L(pt, en)}: ${rot}`, onclick: () => { if (!feita) muda(a * passo, b * passo); } }, L(pt, en))));
  const campo = (eixo, rot) => {
    const inp = h('input', { id: `${id}-${eixo}`, type: 'text', inputmode: 'text', autocomplete: 'off', class: 'campo-num' });
    inp.addEventListener('change', () => { const v = Number(inp.value.replace(',', '.').replace('−', '-')); if (Number.isFinite(v)) { if (eixo === 'lat') lat = Math.max(-90, Math.min(90, v)); else lon = Math.max(-180, Math.min(180, v)); } atualizar(); });
    return { el: h('p', { class: 'passo-campo' }, h('label', { for: `${id}-${eixo}` }, rot), inp), inp };
  };
  const cLat = campo('lat', L('Latitude', 'Latitude')), cLon = campo('lon', L('Longitude', 'Longitude'));
  const pedido = h('p', { class: 'pedido', role: 'status' });
  function atualizar() {
    cLat.inp.value = String(+lat.toFixed(4)).replace('.', L(',', '.')); cLon.inp.value = String(+lon.toFixed(4)).replace('.', L(',', '.'));
    mapa.desenhar(camadas());
    if (!feita) limpar(pedido).append(h('b', {}, L(`Pino ${k + 1} de ${def.alvos.length}: `, `Pin ${k + 1} of ${def.alvos.length}: `)), tx(alvo().pedido));
  }
  const fincar = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return;
    const a = alvo(), tol = a.tol ?? passo * 1.01, bate = (x, y) => Math.abs(x - y) <= tol;
    if (bate(lat, a.lat) && bate(lon, a.lon)) {
      fincados.push(ponto(a.lon, a.lat, a.nome)); som('prensa'); k++;
      aviso(ret, true, { pt: `**${tx(a.nome)}** no lugar: ${grau(a.lat, 'lat')}, ${grau(a.lon, 'lon')}.`, en: `**${tx(a.nome)}** in place: ${grau(a.lat, 'lat')}, ${grau(a.lon, 'lon')}.` });
      if (k >= def.alvos.length) { feita = true; pedido.textContent = L('Todos os pinos no lugar.', 'All pins in place.'); fincar.disabled = true; atualizar(); ctx.aoMeta(); } else atualizar();
      return;
    }
    let fb;
    if (bate(lat, a.lon) && bate(lon, a.lat)) fb = { pt: 'Você trocou a ordem: a **latitude** diz o quanto subir ou descer, a **longitude** diz o quanto andar para os lados.', en: 'You swapped the order: **latitude** says how far up or down, **longitude** how far sideways.' };
    else if (bate(-lat, a.lat) || bate(-lon, a.lon)) fb = { pt: 'O número está certo, o **sinal** não. Sul e oeste são negativos.', en: 'The number is right, the **sign** is not. South and west are negative.' };
    else {
      const ns = bate(lat, a.lat) ? '' : lat < a.lat ? L('mais ao norte', 'further north') : L('mais ao sul', 'further south'), lo = bate(lon, a.lon) ? '' : lon < a.lon ? L('mais a leste', 'further east') : L('mais a oeste', 'further west');
      fb = L(`O lugar fica ${[ns, lo].filter(Boolean).join(' e ')}.`, `The place is ${[ns, lo].filter(Boolean).join(' and ')}.`);
    }
    som('erro'); aviso(ret, false, fb); ctx.aoErro?.(`pino${k}`);
  } }, L('Fincar o pino', 'Place the pin'));
  atualizar();
  return { el: h('div', { class: 'bancada-pino' }, pedido, h('div', { class: 'banc-duas' }, h('div', {}, mapa.el), h('div', { class: 'banc-lado painel-pino' }, rosa, h('div', { class: 'painel-num' }, cLat.el, cLon.el), h('p', { class: 'small' }, L('Também dá para clicar no mapa.', 'You can also click the map.'))))), conf: fincar, ret, pronta: () => feita };
}

// Raio de um buffer: aumentar o alcance até a meta, contando quem fica dentro.
function raio(def, ctx) {
  const id = `rr${++serial}`;
  let km = def.inicial, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' }), conta = h('p', { class: 'conta-viva', role: 'status' }), lista = h('ul', { class: 'raio-lista' });
  const circ = (c, r) => ({ type: 'Polygon', coordinates: [Array.from({ length: 49 }, (_, i) => { const a = (i / 48) * 2 * Math.PI; return [c.lon + (r / 111.32 / Math.cos(c.lat * Math.PI / 180)) * Math.cos(a), c.lat + (r / 110.6) * Math.sin(a)]; })] });
  const dentro = p => def.centros.some(c => haversine(c, p) <= km);
  // posto e comunidade no mesmo lugar: o triângulo cresce e o X cabe dentro, para os dois aparecerem
  const noPosto = p => def.centros.some(c => haversine(c, p) < 2);
  const camadas = () => [
    { tinta: 'sol', nome: { pt: `Até ${f(km, 1)} km do posto`, en: `Within ${f(km, 1)} km of the post` }, feicoes: def.centros.map(c => ({ g: circ(c, km), n: null })), rotulos: false },
    { tinta: 'mata', nome: { pt: 'Dentro', en: 'Inside' }, feicoes: def.pontos.filter(dentro).map(p => ({ ...ponto(p.lon, p.lat, p.nome), r: noPosto(p) ? 11 : 8 })) },
    { tinta: 'urucum', nome: { pt: 'Fora', en: 'Outside' }, feicoes: def.pontos.filter(p => !dentro(p)).map(p => ponto(p.lon, p.lat, p.nome)) },
    { tinta: 'tinta', nome: { pt: 'Posto', en: 'Post' }, feicoes: def.centros.map(c => ({ ...ponto(c.lon, c.lat), r: def.pontos.some(noPosto) ? 5 : 8 })) }].filter(c => c.feicoes.length);
  const mapa = mapaDados({ ...def.mapa, camadas: camadas() });
  const desl = h('input', { id, type: 'range', min: def.min, max: def.max, step: def.passo, value: km });
  const val = h('output', { for: id });
  const atualizar = () => { val.textContent = `${f(km, 1)} km`; const n = def.pontos.filter(dentro).length; conta.textContent = L(`${n} de ${def.pontos.length} comunidades dentro do raio.`, `${n} of ${def.pontos.length} communities inside the radius.`); lista.replaceChildren(...def.pontos.map(p => h('li', { class: dentro(p) ? 'in' : '' }, p.nome, h('span', { class: 'visualmente-oculto' }, dentro(p) ? L(', dentro', ', inside') : L(', fora', ', outside'))))); mapa.desenhar(camadas()); };
  desl.addEventListener('input', () => { km = Number(desl.value); atualizar(); });
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return;
    if (km >= def.certo[0] - 1e-9 && km <= def.certo[1] + 1e-9) { feita = true; desl.disabled = true; som('prensa'); aviso(ret, true, def.ok); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, km < def.certo[0] ? def.pouco : def.muito); ctx.aoErro?.(`raio:${km}`); }
  } }, t('conferir'));
  atualizar();
  return { el: h('div', { class: 'bancada-raio banc-duas' }, mapa.el, h('div', { class: 'banc-lado' }, h('div', { class: 'deslizante' }, h('label', { for: id }, L('Raio do buffer', 'Buffer radius')), desl, val), conta, lista)), conf, ret, pronta: () => feita };
}

// Comparar versões do mesmo mapa (projeções, classes, resoluções) e escolher a que responde à pergunta.
function comparar(def, ctx) {
  const id = `cp${++serial}`;
  let sel = def.inicial ?? 0, feita = false;
  const vistas = new Set([sel]);
  const area = h('div', { class: 'cp-area' }), numeros = h('div', {}), ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const ver = () => { const o = def.opcoes[sel]; const m = mapaDados({ ...def.mapa, ...o.mapa });
    limpar(area).append(m.el); limpar(numeros).append(o.numeros ? h('div', { role: 'status' }, h('dl', { class: 'cp-numeros' }, o.numeros.map(([a, b]) => h('div', {}, h('dt', {}, tx(a)), h('dd', {}, tx(b)))))) : null); };
  const ops = h('fieldset', { class: 'cp-ops' }, h('legend', {}, tx(def.legenda) || L('Versões do mapa', 'Map versions')),
    def.opcoes.map((o, i) => h('label', { class: 'cp-op' }, h('input', { type: 'radio', name: id, value: i, checked: i === sel, onchange: () => { sel = i; vistas.add(i); som('mover'); ver(); } }), rico(o.rotulo, 'span'))));
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return; const o = def.opcoes[sel];
    if (o.ok) { feita = true; ops.querySelectorAll('input').forEach(i => { i.disabled = true; }); som('prensa'); aviso(ret, true, o.fb); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, o.fb, vistas.size < def.opcoes.length ? { pt: 'Experimente também as outras versões antes de escolher.', en: 'Try the other versions too before choosing.' } : ''); ctx.aoErro?.(`comparar:${sel}`); }
  } }, tx(def.botao) || L('Ficar com esta versão', 'Keep this version'));
  ver();
  return { el: h('div', { class: 'bancada-comparar banc-duas' }, h('div', {}, area), h('div', { class: 'banc-lado' }, ops, numeros)), conf, ret, pronta: () => feita };
}

// Montar um caminho numa rede, parada por parada, e comparar com o melhor caminho para o critério pedido.
function rota(def, ctx) {
  let cam = [def.de], feita = false;
  const no = Object.fromEntries(def.nos.map(n => [n.id, n]));
  const via = (a, b) => def.vias.find(v => (v.a === a && v.b === b) || (!v.maoUnica && v.a === b && v.b === a));
  const soma = (c, k) => c.slice(1).reduce((x, b, i) => x + via(c[i], b)[k], 0);
  const melhor = menorCaminho(def.nos.map(n => n.id), def.vias.filter(v => !v.fechada), def.de, def.para, def.criterio);
  const lin = v => ({ g: { type: 'LineString', coordinates: [[no[v.a].lon, no[v.a].lat], ...(v.meio || []), [no[v.b].lon, no[v.b].lat]] }, n: null });
  const naRota = v => cam.slice(1).some((b, i) => via(cam[i], b) === v);
  const camadas = () => [
    { tinta: 'mar', nome: { pt: 'Caminhos', en: 'Ways' }, feicoes: def.vias.filter(v => !v.fechada && !naRota(v)).map(lin) },
    { tinta: 'tinta', nome: { pt: 'Interditado', en: 'Closed' }, feicoes: def.vias.filter(v => v.fechada).map(lin) },
    { tinta: 'urucum', nome: { pt: 'Sua rota', en: 'Your route' }, feicoes: def.vias.filter(naRota).map(lin) },
    { tinta: 'sol', nome: { pt: 'Paradas', en: 'Stops' }, feicoes: def.nos.map(n => ponto(n.lon, n.lat, n.nome)) }].filter(c => c.feicoes.length);
  const mapa = mapaDados({ ...def.mapa, camadas: camadas() });
  const lista = h('div', { class: 'rota-ops' }), placar = h('p', { class: 'conta-viva', role: 'status' }), ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  function atualizar(foco) {
    mapa.desenhar(camadas());
    const aqui = cam[cam.length - 1];
    placar.textContent = `${cam.map(i => tx(no[i].nome)).join(' › ')} · ${f(soma(cam, 'km'), 1)} km · ${f(soma(cam, 'min'))} min`;
    const saidas = def.vias.filter(v => v.a === aqui || (!v.maoUnica && v.b === aqui)).map(v => [v, v.a === aqui ? v.b : v.a]);
    limpar(lista).append(feita ? null : h('p', { class: 'small' }, L(`De ${tx(no[aqui].nome)} dá para ir a:`, `From ${tx(no[aqui].nome)} you can go to:`)),
      feita ? null : saidas.map(([v, b]) => h('button', { type: 'button', class: 'btn alt mini', disabled: v.fechada || cam.includes(b) ? true : null, onclick: () => { cam.push(b); som('mover'); atualizar(true); } }, `${tx(no[b].nome)} · ${f(v.km, 1)} km · ${f(v.min)} min`, v.fechada ? L(' (interditado)', ' (closed)') : '')),
      feita ? null : h('button', { type: 'button', class: 'btn alt mini', disabled: cam.length < 2 ? true : null, onclick: () => { cam.pop(); atualizar(true); } }, L('Voltar uma parada', 'Back one stop')));
    conf.disabled = aqui !== def.para || feita;
    if (foco) (aqui === def.para ? conf : lista.querySelector('button:not([disabled])'))?.focus();
  }
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    const meu = soma(cam, def.criterio);
    if (meu <= melhor.total + 1e-9) { feita = true; som('prensa'); aviso(ret, true, def.ok); atualizar(); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, L(`A rota chega, mas gasta ${f(meu, 1)} ${def.criterio}. Existe outra com menos.`, `The route gets there, but takes ${f(meu, 1)} ${def.criterio}. There is a shorter one.`), def.dica); ctx.aoErro?.(`rota:${cam.join('-')}`.slice(0, 80)); }
  } }, L('Entregar a rota', 'Hand in the route'));
  atualizar();
  return { el: h('div', { class: 'bancada-rota banc-duas' }, mapa.el, h('div', { class: 'banc-lado' }, placar, lista)), conf, ret, pronta: () => feita };
}

// Imagem em pixels: mexer no corte de um índice até separar as duas classes.
function corte(def, ctx) {
  const id = `ct${++serial}`;
  let c = def.inicial, feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' }), conta = h('p', { class: 'conta-viva', role: 'status' });
  const tot = def.grade.length * def.grade[0].length;
  const cont = () => def.grade.flat().filter(v => v >= c).length;
  const tela = () => {
    const n = def.grade[0].length, m = def.grade.length, z = 24;
    return s('svg', { viewBox: `0 0 ${n * z} ${m * z}`, class: 'pixels', role: 'img', 'aria-label': tx(def.descricao) }, def.grade.flatMap((lin, i) => lin.map((v, k) => {
      const on = v >= c;
      return s('g', {}, s('rect', { x: k * z, y: i * z, width: z, height: z, class: on ? 'px-on' : 'px-off' }), on ? s('path', { d: `M${k * z + 4} ${i * z + 17}l4-8l4 8m1 0l4-8l4 8`, class: 'px-risco' }) : s('path', { d: `M${k * z + 4} ${i * z + 14}q4-5 8 0t8 0`, class: 'px-risco2' }), def.numeros ? s('text', { x: k * z + z / 2, y: i * z + 15 }, String(v)) : null);
    })));
  };
  const quadro = h('div', { class: 'pixels-quadro' });
  const desl = h('input', { id, type: 'range', min: def.min, max: def.max, step: def.passo, value: c }), val = h('output', { for: id });
  const atualizar = () => { limpar(quadro).append(tela()); val.textContent = f(c, 2); const n = cont(); conta.textContent = L(`${n} de ${tot} pixels marcados como ${tx(def.classe)} (${f((n / tot) * 100)}%).`, `${n} of ${tot} pixels marked as ${tx(def.classe)} (${f((n / tot) * 100)}%).`); };
  desl.addEventListener('input', () => { c = Number(desl.value); atualizar(); });
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return;
    if (c >= def.certo[0] - 1e-9 && c <= def.certo[1] + 1e-9) { feita = true; desl.disabled = true; som('prensa'); aviso(ret, true, def.ok); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, c < def.certo[0] ? def.pouco : def.muito); ctx.aoErro?.(`corte:${c}`); }
  } }, t('conferir'));
  atualizar();
  return { el: h('div', { class: 'bancada-corte banc-duas' }, quadro, h('div', { class: 'banc-lado' }, h('div', { class: 'deslizante' }, h('label', { for: id }, tx(def.rotulo)), desl, val), conta)), conf, ret, pronta: () => feita };
}

// Consertar um polígono que se cruza: trocar a ordem dos cantos na lista.
function vertices(def, ctx) {
  let ord = def.pontos.map((_, i) => i), feita = false;
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' }), lista = h('ol', { class: 'cartoes' });
  const anel = () => { const c = ord.map(i => def.pontos[i].slice(0, 2)); return [...c, c[0]]; };
  const mapa = mapaDados({ ...def.mapa, camadas: [] });
  const atualizar = foco => {
    const ruim = cruzaSozinha(anel());
    mapa.desenhar([{ tinta: ruim ? 'urucum' : 'mata', nome: ruim ? { pt: 'Contorno se cruza', en: 'Outline crosses itself' } : { pt: 'Contorno simples', en: 'Simple outline' }, feicoes: [{ g: { type: 'Polygon', coordinates: [anel()] } }] },
      { tinta: 'tinta', nome: { pt: 'Cantos', en: 'Corners' }, feicoes: ord.map((i, k) => ponto(def.pontos[i][0], def.pontos[i][1], `${k + 1}. ${tx(def.pontos[i][2])}`)) }]);
    limpar(lista).append(ord.map((i, k) => h('li', { class: 'cartao-inst' }, h('span', { class: 'cartao-n', 'aria-hidden': 'true' }, k + 1), h('span', { class: 'cartao-txt' }, tx(def.pontos[i][2])),
      h('span', { class: 'cartao-mover' }, [[-1, '↑', L('Subir', 'Move up')], [1, '↓', L('Descer', 'Move down')]].map(([d, s1, r]) => h('button', { type: 'button', class: 'mover', 'aria-label': `${r}: ${tx(def.pontos[i][2])}`, disabled: feita || k + d < 0 || k + d >= ord.length ? true : null, onclick: () => { [ord[k], ord[k + d]] = [ord[k + d], ord[k]]; som('mover'); atualizar([k + d, d]); } }, s1))))));
    if (foco) { const bs = lista.children[foco[0]].querySelectorAll('.mover'); (bs[foco[1] < 0 ? 0 : 1].disabled ? bs[foco[1] < 0 ? 1 : 0] : bs[foco[1] < 0 ? 0 : 1]).focus(); }
  };
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return;
    if (!cruzaSozinha(anel())) { feita = true; som('prensa'); aviso(ret, true, def.ok); atualizar(); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, def.fb); ctx.aoErro?.('vertices'); }
  } }, L('Conferir o contorno', 'Check the outline'));
  atualizar();
  return { el: h('div', { class: 'bancada-vertices' }, h('div', { class: 'banc-duas' }, mapa.el, h('div', { class: 'banc-lado' }, lista))), conf, ret, pronta: () => feita };
}

// Ordem das camadas: a primeira da lista é impressa por cima. Cada camada também pode ser escondida.
function camadas(def, ctx) {
  let ord = def.embaralho.slice(), feita = false; const oculta = new Set();
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' }), lista = h('ol', { class: 'cartoes' });
  const mapa = mapaDados({ ...def.mapa, camadas: [] });
  const atualizar = foco => {
    mapa.desenhar([...ord].reverse().map(i => ({ ...def.camadas[i], visivel: !oculta.has(i) })));
    limpar(lista).append(ord.map((i, k) => { const c = def.camadas[i]; return h('li', { class: 'cartao-inst' }, h('span', { class: 'cartao-n', 'aria-hidden': 'true' }, k + 1),
      h('label', { class: 'cartao-txt' }, h('input', { type: 'checkbox', checked: !oculta.has(i), onchange: e => { if (e.target.checked) oculta.delete(i); else oculta.add(i); atualizar(); } }), ' ', tx(c.nome)),
      h('span', { class: 'cartao-mover' }, [[-1, '↑', L('Pôr mais em cima', 'Bring forward')], [1, '↓', L('Pôr mais embaixo', 'Send back')]].map(([d, s1, r]) => h('button', { type: 'button', class: 'mover', 'aria-label': `${r}: ${tx(c.nome)}`, disabled: feita || k + d < 0 || k + d >= ord.length ? true : null, onclick: () => { [ord[k], ord[k + d]] = [ord[k + d], ord[k]]; som('mover'); atualizar([k + d, d]); } }, s1)))); }));
    if (foco) { const bs = lista.children[foco[0]].querySelectorAll('.mover'); [...bs].find(b => !b.disabled)?.focus(); }
  };
  const conf = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    if (feita) return;
    if (oculta.size) { som('erro'); aviso(ret, false, { pt: 'Tem camada escondida. O mapa pedido mostra todas.', en: 'A layer is hidden. The map requested shows them all.' }); return; }
    if (ord.every((v, k) => v === def.certa[k])) { feita = true; som('prensa'); aviso(ret, true, def.ok); atualizar(); ctx.aoMeta(); }
    else { som('erro'); aviso(ret, false, def.fb); ctx.aoErro?.(`camadas:${ord.join('')}`); }
  } }, L('Conferir as camadas', 'Check the layers'));
  atualizar();
  return { el: h('div', { class: 'bancada-camadas' }, h('div', { class: 'banc-duas' }, mapa.el, h('div', { class: 'banc-lado' }, h('p', { class: 'small' }, L('O número 1 é impresso por cima de todas.', 'Number 1 is printed on top of the others.')), lista))), conf, ret, pronta: () => feita };
}

// Classificar: cada item recebe uma categoria (botões de opção nativos).
function classificar(def, ctx) {
  const id = `cl${++serial}`;
  let feita = false;
  const linhas = def.itens.map((it, i) => {
    const nome = `${id}-${i}`;
    const fb = h('p', { class: 'cl-fb', 'aria-live': 'polite' });
    const fs = h('fieldset', { class: 'cl-item' },
      h('legend', {}, rico(it.texto, 'span')),
      h('div', { class: 'cl-opcoes' }, def.categorias.map(c => h('label', { class: 'cl-op' },
        h('input', { type: 'radio', name: nome, value: c.id, onchange: () => som('clique') }), h('span', {}, tx(c.texto))))),
      fb);
    return { it, fs, fb, nome };
  });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const conferir = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    let certas = 0, vazias = 0;
    linhas.forEach(({ it, fs, fb, nome }) => {
      const v = fs.querySelector(`input[name="${nome}"]:checked`)?.value;
      fs.classList.remove('certo', 'errado');
      fb.textContent = '';
      if (!v) { vazias++; return; }
      if (v === it.certa) { certas++; fs.classList.add('certo'); }
      else { fs.classList.add('errado'); fb.textContent = tx(it.fb) || L('Releia o caderno de palavras.', 'Reread the word notebook.'); }
    });
    const total = linhas.length;
    if (certas === total) {
      limpar(ret).append(h('p', { class: 'ok' }, L(`Todas as ${total} certas.`, `All ${total} correct.`)));
      if (!feita) { feita = true; ctx.aoMeta(); }
    } else {
      som('erro');
      const msg = vazias ? L(`${certas} de ${total} certas; faltam ${vazias} sem resposta.`, `${certas} of ${total} correct; ${vazias} still unanswered.`)
        : L(`${certas} de ${total} certas. As marcadas têm uma explicação embaixo.`, `${certas} of ${total} correct. The marked ones have an explanation underneath.`);
      limpar(ret).append(h('p', {}, msg));
      ctx.aoErro?.(`classificar:${certas}/${total}`);
    }
  } }, t('conferir'));
  return { el: h('div', { class: 'bancada-classificar banc-duas' }, h('div', {}, h('p', { class: 'cl-ajuda' }, L('Bata um carimbo em cada linha.', 'Stamp each row once.')), ...linhas.map(l => l.fs)), ctx.ilustra?.()), conf: conferir, ret, pronta: () => feita };
}

// Ordenar: pôr os passos na sequência certa, com os botões ↑ ↓ ou arrastando. def.cartoes vem na ordem CERTA.
function ordenar(def, ctx) {
  let ordem = [...(def.embaralho || def.cartoes.map((_, i) => i).reverse())];
  let feita = false;
  const lista = h('ol', { class: 'cartoes' });
  const ret = h('div', { class: 'retorno-area', 'aria-live': 'polite' });
  const recuo = c => (c.recuo ? ` recuo-${c.recuo}` : '');

  function desenhar(focoIdx = null, focoDir = null) {
    limpar(lista).append(ordem.map((k, pos) => {
      const c = def.cartoes[k];
      const cima = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Subir: ${tx(c.texto)}`, `Move up: ${tx(c.texto)}`), disabled: pos === 0 || feita ? true : null, onclick: () => trocar(pos, pos - 1, 'cima') }, '↑');
      const baixo = h('button', { class: 'mover', type: 'button', 'aria-label': L(`Descer: ${tx(c.texto)}`, `Move down: ${tx(c.texto)}`), disabled: pos === ordem.length - 1 || feita ? true : null, onclick: () => trocar(pos, pos + 1, 'baixo') }, '↓');
      const li = h('li', { class: `cartao-inst${recuo(c)}`, 'data-pos': pos, draggable: feita ? null : 'true' },
        h('span', { class: 'cartao-n', 'aria-hidden': 'true' }, pos + 1),
        h('span', { class: 'cartao-txt' }, rico(c.texto, 'span')),
        h('span', { class: 'cartao-mover' }, cima, baixo));
      arrastavel(li, pos);
      return li;
    }));
    if (focoIdx != null) lista.children[focoIdx]?.querySelector(focoDir === 'cima' ? '.mover' : '.mover:last-child')?.focus();
  }
  function trocar(a, b, dir) {
    if (b < 0 || b >= ordem.length) return;
    [ordem[a], ordem[b]] = [ordem[b], ordem[a]];
    som('mover');
    lista.querySelectorAll('.cartao-inst').forEach(x => x.classList.remove('certo', 'errado'));
    desenhar(b, dir === 'cima' && b === 0 ? 'baixo' : dir === 'baixo' && b === ordem.length - 1 ? 'cima' : dir);
    anunciar(L(`${tx(def.cartoes[ordem[b]].texto)}: agora na posição ${b + 1}.`, `${tx(def.cartoes[ordem[b]].texto)}: now in position ${b + 1}.`));
  }
  // arrastar (ponteiro): soltar sobre outro cartão troca de lugar
  let origem = null;
  function arrastavel(li, pos) {
    li.addEventListener('dragstart', e => { origem = pos; li.classList.add('arrastando'); e.dataTransfer?.setData('text/plain', String(pos)); });
    li.addEventListener('dragend', () => li.classList.remove('arrastando'));
    li.addEventListener('dragover', e => { e.preventDefault(); li.classList.add('alvo-drop'); });
    li.addEventListener('dragleave', () => li.classList.remove('alvo-drop'));
    li.addEventListener('drop', e => {
      e.preventDefault(); li.classList.remove('alvo-drop');
      if (origem == null || origem === pos) return;
      const [x] = ordem.splice(origem, 1);
      ordem.splice(pos, 0, x);
      origem = null; som('mover'); desenhar();
    });
  }
  const conferir = h('button', { class: 'btn primario foco-btn', type: 'button', onclick: () => {
    const els = [...lista.children];
    let primeiroErro = -1;
    ordem.forEach((k, pos) => {
      const ok = def.cartoes[pos] && tx(def.cartoes[k].texto) === tx(def.cartoes[pos].texto); // cartões iguais podem trocar entre si
      els[pos].classList.toggle('certo', ok); els[pos].classList.toggle('errado', !ok);
      if (!ok && primeiroErro < 0) primeiroErro = pos;
    });
    if (primeiroErro < 0) {
      limpar(ret).append(h('p', { class: 'ok' }, L('A sequência funciona do começo ao fim.', 'The sequence works from start to finish.')));
      if (!feita) { feita = true; desenhar(); executar(); }
    } else {
      som('erro');
      const k = ordem[primeiroErro];
      const certos = ordem.filter((x, p) => tx(def.cartoes[x].texto) === tx(def.cartoes[p].texto)).length;
      limpar(ret).append(h('p', {}, L(`${certos} de ${ordem.length} no lugar certo. O cartão ${primeiroErro + 1} ainda não:`, `${certos} of ${ordem.length} in the right place. Card ${primeiroErro + 1} is not yet:`)),
        def.cartoes[k].fb ? rico(def.cartoes[k].fb, 'p', { class: 'small' }) : null);
      ctx.aoErro?.(`ordenar:${certos}/${ordem.length}`);
    }
  } }, L('Conferir a ordem', 'Check the order'));
  // depois de acertar, "executa" a sequência: cada cartão acende por vez
  async function executar() {
    conferir.hidden = true;
    const els = [...lista.children];
    for (const el of els) { el.classList.add('rodando'); som('passo'); await espera(260); el.classList.remove('rodando'); el.classList.add('feito'); }
    ctx.aoMeta();
  }
  desenhar();
  return { el: h('div', { class: 'bancada-ordenar' },
    h('p', { class: 'dica-teclado small' }, L('Use ↑ e ↓ em cada cartão, ou arraste. Depois confira.', 'Use ↑ and ↓ on each card, or drag. Then check.')),
    h('div', { class: 'banc-duas' }, lista, ctx.ilustra?.())), conf: conferir, ret, pronta: () => feita };
}

const TIPOS = { tabela, pino, raio, comparar, rota, corte, vertices, camadas, classificar, ordenar };
export function criarBancada(def, ctx) {
  const fn = TIPOS[def.tipo];
  if (!fn) throw new Error('bancada desconhecida: ' + def.tipo);
  return fn(def, ctx);
}
