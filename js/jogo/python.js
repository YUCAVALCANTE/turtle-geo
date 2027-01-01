// Turtle.geo: conversa com o Python que roda no worker (js/python/trabalhador.js).
// preparar(pacotes) adianta o download; rodar(pedido) devolve { ok, saida, erro, camadas, verifica } ou { falha } se o Python não abriu.
import { trabalhando } from './espera.js';
let W = null, n = 0;
const espera = new Map();
const TEMPO = 15000; // depois de começar a rodar; o download não conta

function trabalhador() {
  if (W) return W;
  W = new Worker(new URL('../python/trabalhador.js', import.meta.url));
  W.onmessage = e => {
    const p = espera.get(e.data.id);
    if (!p) return;
    if (e.data.fase === 'rodando') { p.aoRodar?.(); p.t = setTimeout(() => { desligar(); p.ok({ ok: false, erro: { tipo: 'Tempo' }, saida: '', camadas: [] }); }, TEMPO); return; }
    clearTimeout(p.t); espera.delete(e.data.id);
    if (e.data.morto) desligar(); // o Python deste worker ficou pela metade: o próximo pedido abre outro
    p.ok(e.data.falha ? { falha: e.data.falha } : e.data.r || {});
  };
  W.onerror = e => { e.preventDefault?.(); const ps = [...espera.values()]; desligar(); ps.forEach(p => p.ok({ falha: e.message || 'worker' })); };
  return W;
}
function desligar() { W?.terminate(); W = null; espera.forEach(p => clearTimeout(p.t)); espera.clear(); }

function pedir(tipo, pedido, aoRodar) {
  return new Promise(ok => {
    const id = ++n;
    espera.set(id, { ok, aoRodar });
    try { trabalhador().postMessage({ id, tipo, pedido }); } catch (e) { espera.delete(id); ok({ falha: String(e) }); }
  });
}
export const preparar = pacotes => pedir('preparar', { pacotes });
export const rodar = (pedido, aoRodar) => trabalhando(pedir('rodar', pedido, aoRodar));
