// Turtle.geo: sons sintetizados na hora (WebAudio), sem arquivos. O tema é a feira de cordel: viola de corda dupla na
// escala nordestina (com a quarta aumentada e a sétima menor), batida de zabumba e o "toc" do bloco de madeira na prensa.
// Ligados por padrão; o botão do topo desliga. Nada toca antes da primeira interação (regra dos navegadores).
let ligado = true, AC = null, saida = null;
export const somLigado = () => ligado;
export function ligarSom(v) { ligado = !!v; }

const G = 196, r = n => G * 2 ** (n / 12); // semitons a partir do sol
const N = { sol: r(0), la: r(2), si: r(4), dos: r(6), re: r(7), mi: r(9), fa: r(10), sol2: r(12), la2: r(14), si2: r(16), dos2: r(18), re2: r(19), sol3: r(24) };

function ctx() {
  if (!AC) {
    AC = new (window.AudioContext || window.webkitAudioContext)();
    saida = AC.createGain(); saida.gain.value = 0.13; saida.connect(AC.destination);
  }
  if (AC.state === 'suspended') AC.resume();
  return AC;
}
// Corda de viola: duas ondas quase iguais, com o brilho sumindo depressa
function corda(f, t, dur = 0.7, vol = 0.8) {
  const lp = AC.createBiquadFilter(), e = AC.createGain();
  lp.type = 'lowpass'; lp.frequency.setValueAtTime(5200, t); lp.frequency.exponentialRampToValueAtTime(700, t + dur * 0.7);
  e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(vol * 0.6, t + 0.004); e.gain.exponentialRampToValueAtTime(0.0008, t + dur);
  lp.connect(e).connect(saida);
  [f, f * 1.004].forEach(q => { const o = AC.createOscillator(); o.type = 'sawtooth'; o.frequency.value = q; o.connect(lp); o.start(t); o.stop(t + dur + 0.05); });
}
function batida(t, f, dur, vol, tipo = 'sine') {
  const o = AC.createOscillator(), e = AC.createGain();
  o.type = tipo; o.frequency.setValueAtTime(f, t); o.frequency.exponentialRampToValueAtTime(f * 0.5, t + dur);
  e.gain.setValueAtTime(0, t); e.gain.linearRampToValueAtTime(vol, t + 0.004); e.gain.exponentialRampToValueAtTime(0.0008, t + dur);
  o.connect(e).connect(saida); o.start(t); o.stop(t + dur + 0.03);
}
const zabumba = (t, v = 1.2) => batida(t, 120, 0.24, v);
const madeira = (t, f = 720, v = 0.7) => batida(t, f, 0.05, v, 'triangle');
const frase = (t, ns, passo = 0.09) => ns.forEach((n, i) => corda(N[n], t + i * passo, 0.7));

const SONS = {
  clique: t => madeira(t),
  mover: t => { madeira(t, 520); madeira(t + 0.05, 640, 0.4); },
  passo: t => corda(N.re, t, 0.4, 0.5),
  virar: t => { madeira(t, 420, 0.5); corda(N.sol, t + 0.03, 0.4, 0.4); },
  prensa: t => { zabumba(t); madeira(t + 0.1, 300, 0.7); },
  ok: t => { frase(t, ['si', 're', 'sol2'], 0.07); zabumba(t + 0.14, 0.7); },
  erro: t => { zabumba(t, 0.8); corda(N.la, t + 0.07, 0.45, 0.5); },
  fim: t => { frase(t, ['sol', 'si', 'dos', 're', 'fa', 'mi', 're', 'sol2']); [0, 0.27, 0.36, 0.63].forEach(d => zabumba(t + d, 0.8)); },
  conquista: t => { frase(t, ['re', 'mi', 'fa', 'sol2', 'la2', 'si2']); zabumba(t + 0.45); },
  nivel: t => { frase(t, ['sol', 're', 'sol2', 'si2', 'dos2', 're2', 'sol3'], 0.08); [0, 0.24, 0.32, 0.56].forEach(d => zabumba(t + d, 0.9)); },
};
export function som(tipo) {
  if (!ligado || !SONS[tipo]) return;
  try { const c = ctx(); SONS[tipo](c.currentTime + 0.01); } catch { /* sem áudio, sem problema */ }
}
