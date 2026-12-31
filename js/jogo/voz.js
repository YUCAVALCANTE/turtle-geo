// Turtle.geo: a voz do bicho, calculada na hora com Web Audio, sem arquivo. Tem controle próprio nos ajustes, separado dos sons
// do jogo. Toca quando a pessoa termina uma lição ou clica no bicho; nunca sozinha.
let ligada = true, a = null, saida = null;
export const vozLigada = () => ligada;
export function ligarVoz(v) { ligada = !!v; }

function falar(t) {
  const tom = (f, t, d, v, tipo = 'sine', { ate = f, ataque = 0.006, meio = 0 } = {}) => {
    const o = a.createOscillator(), g = a.createGain(); o.type = tipo; o.frequency.setValueAtTime(f, t);
    if (meio) o.frequency.exponentialRampToValueAtTime(meio, t + d * 0.4);
    o.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    o.connect(g).connect(saida); o.start(t); o.stop(t + d + 0.03);
  };
  const sopro = (t, d, v, f, { ate = f, q = 1, ataque = 0.01, tipo = 'bandpass' } = {}) => {
    const n = Math.ceil(a.sampleRate * d), b = a.createBuffer(1, n, a.sampleRate), x = b.getChannelData(0); for (let i = 0; i < n; i++) x[i] = Math.random() * 2 - 1;
    const s = a.createBufferSource(), k = a.createBiquadFilter(), g = a.createGain(); s.buffer = b; k.type = tipo; k.Q.value = q; k.frequency.setValueAtTime(f, t); k.frequency.exponentialRampToValueAtTime(ate, t + d);
    g.gain.setValueAtTime(0.0001, t); g.gain.linearRampToValueAtTime(v, t + ataque); g.gain.exponentialRampToValueAtTime(0.0001, t + d);
    s.connect(k).connect(g).connect(saida); s.start(t);
  };
  const gota = (f, t, v = 0.4, sobe = 2.2, d = 0.09) => tom(f, t, d, v, 'sine', { ate: f * sobe });
  sopro(t, .3, .7, 900, { ate: 1700, q: 1.2, ataque: .03 }); sopro(t + .42, .5, .4, 1500, { ate: 600, q: 1, ataque: .2 }); [0, .14, .22].forEach((d, i) => gota(330 + i * 90, t + .95 + d, .3, 1.9)); return 1.3;
}
let ultima = 0;
export function vozDoBicho() {
  if (!ligada || document.hidden || performance.now() - ultima < 900) return;
  try {
    if (!a) { a = new (window.AudioContext || window.webkitAudioContext)(); saida = a.createGain(); saida.gain.value = 0.84; saida.connect(a.destination); }
    if (a.state === 'suspended') a.resume();
    ultima = performance.now(); falar(a.currentTime + 0.02);
  } catch { /* sem áudio, sem problema */ }
}
