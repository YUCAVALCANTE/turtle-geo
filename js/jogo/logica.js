// Turtle.geo: regras puras (sem tela), testadas em testes/jogo.mjs. Distância na esfera, rede, números digitados, níveis e XP.

const RAD = Math.PI / 180;
// Distância em km entre dois pontos { lat, lon } na esfera de raio 6371 km
export function haversine(a, b) {
  const dp = (b.lat - a.lat) * RAD, dl = (b.lon - a.lon) * RAD;
  const x = Math.sin(dp / 2) ** 2 + Math.cos(a.lat * RAD) * Math.cos(b.lat * RAD) * Math.sin(dl / 2) ** 2;
  return 2 * 6371 * Math.asin(Math.sqrt(x));
}
// Dijkstra simples (as redes do jogo têm menos de 20 paradas)
export function menorCaminho(nos, vias, de, para, peso) {
  const dist = Object.fromEntries(nos.map(n => [n, Infinity])), ant = {}, abertos = new Set(nos);
  dist[de] = 0;
  while (abertos.size) {
    const u = [...abertos].reduce((m, n) => (dist[n] < dist[m] ? n : m));
    abertos.delete(u);
    if (u === para || dist[u] === Infinity) break;
    for (const v of vias) {
      const b = v.a === u ? v.b : v.b === u && !v.maoUnica ? v.a : null;
      if (b && dist[u] + v[peso] < dist[b]) { dist[b] = dist[u] + v[peso]; ant[b] = u; }
    }
  }
  const c = [para]; while (ant[c[0]]) c.unshift(ant[c[0]]);
  return { total: dist[para], caminho: c };
}
// O anel (fechado) cruza a si mesmo?
export function cruzaSozinha(anel) {
  const o = (p, q, r) => Math.sign((q[0] - p[0]) * (r[1] - p[1]) - (q[1] - p[1]) * (r[0] - p[0]));
  const n = anel.length - 1;
  for (let i = 0; i < n; i++) for (let j = i + 2; j < n; j++) {
    if (i === 0 && j === n - 1) continue;
    const [a, b, c, d] = [anel[i], anel[i + 1], anel[j], anel[j + 1]];
    if (o(a, b, c) !== o(a, b, d) && o(c, d, a) !== o(c, d, b)) return true;
  }
  return false;
}

// ---------- números digitados ----------
// Arredonda para exibir (vírgula em PT, separador de milhar)
export function fmt(x, casas = 1, lang = 'pt') {
  if (x == null || Number.isNaN(x)) return '—';
  const r = Math.round(x * 10 ** casas) / 10 ** casas;
  return r.toLocaleString(lang === 'en' ? 'en-US' : 'pt-BR', { maximumFractionDigits: casas });
}
// Lê um número digitado em PT ou EN ("12,5", "12.5", " 3 ", "1.000.000" e "1 000 000" valem um milhão)
export function lerNumero(txt) {
  let s = String(txt ?? '').trim().replace(/\s/g, '').replace('−', '-');
  if (/^\d{1,3}([.,]\d{3}){2,}$/.test(s)) s = s.replace(/[.,]/g, '');
  s = s.replace(',', '.');
  if (!/^[-+]?(\d+\.?\d*|\.\d+)$/.test(s)) return null;
  return Number(s);
}
// Confere um número digitado: resp = { valor, tol?, erros?: [{ valor, fb }] }
export function conferirNumero(txt, resp) {
  let x = lerNumero(txt);
  if (x == null) return { ok: false, motivo: 'invalido' };
  const tol = resp.tol ?? 0;
  // "1.250" pode ser mil duzentos e cinquenta ou um vírgula vinte e cinco: vale a leitura que combina com a resposta
  if (/^-?\d{1,3}[.,]\d{3}$/.test(txt.trim()) && Math.abs(resp.valor) >= 100) x = Number(txt.trim().replace(/[.,]/, ''));
  if (Math.abs(x - resp.valor) <= tol + 1e-9) return { ok: true, x, alvo: resp.valor };
  const erro = (resp.erros || []).find(e => Math.abs(x - e.valor) <= (e.tol ?? tol) + 1e-9);
  return { ok: false, motivo: erro ? 'conhecido' : 'longe', erro, x, alvo: resp.valor };
}

// ---------- calibração das previsões ----------
// previsoes: lista de { conf: 1 | 2 | 3, certa: bool }. Devolve, por nível de certeza, quantas e quantas certas.
export function calibracao(previsoes) {
  const niveis = [1, 2, 3].map(conf => {
    const l = previsoes.filter(p => p.conf === conf);
    return { conf, total: l.length, certas: l.filter(p => p.certa).length };
  });
  const surpresas = previsoes.filter(p => p.conf === 3 && !p.certa).length;
  return { niveis, surpresas, total: previsoes.length };
}

// ---------- XP e nível (como no Silk.web: o nível sobe a cada faixa de XP) ----------
export const XP = { licao: 20, desafio: 40, semErro: 10, revisao: 5, diagnostico: 10 };
// Faixas crescentes: 0, 40, 100, 180, 280, 400, 540, 700...
export function limiteNivel(k) { return 20 * k * (k + 1); }
export function nivelPorXP(xp) {
  let k = 0;
  while (xp >= limiteNivel(k + 1)) k++;
  const base = limiteNivel(k), prox = limiteNivel(k + 1);
  return { nivel: k + 1, dentro: xp - base, faixa: prox - base };
}
