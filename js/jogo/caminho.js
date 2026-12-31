// Turtle.geo: a tartaruga vai até a lição da vez no mapa. Sai da lição em que a pessoa estava da última vez e passa por cada etiqueta
// do caminho. Toca uma vez, só quando a lição aparece na tela; com "reduzir animações", já aparece no lugar certo.
const CHAVE = 'turtle-geo-caminho'; // só para saber de onde ele vem; não é progresso e não vai para a conta
const ler = () => { try { return localStorage.getItem(CHAVE); } catch { return null; } };
const guardar = id => { try { localStorage.setItem(CHAVE, id); } catch { /* sem armazenamento */ } };
const VELOCIDADE = 200; // px por segundo

export function andarNoMapa(raiz, ordem) {
  const bicho = raiz.querySelector('.marco-anda'), marco = bicho?.closest('.marco');
  if (!marco) return;
  const id = marco.dataset.licao, de = ordem.indexOf(ler()), ate = ordem.indexOf(id);
  if (de < 0 || de >= ate || document.documentElement.classList.contains('sem-movimento') || !bicho.animate || !window.IntersectionObserver) { guardar(id); return; }
  let anims = [];
  const armar = () => {
    // as etiquetas à vista entre a lição de antes e a de agora; se a de antes está recolhida, ele entra pela esquerda
    const fim = marco.getBoundingClientRect(), pontos = [];
    for (const outro of ordem.slice(Math.max(de, ate - 4), ate)) {
      const li = raiz.querySelector(`.marco[data-licao="${outro}"]`);
      if (li?.offsetParent) { const r = li.getBoundingClientRect(); pontos.push([r.left - fim.left, r.top - fim.top]); }
    }
    if (!pontos.length) pontos.push([-Math.min(260, bicho.getBoundingClientRect().right), 0]);
    pontos.push([0, 0]);
    const trechos = pontos.slice(1).map(([x, y], i) => Math.hypot(x - pontos[i][0], y - pontos[i][1])), total = trechos.reduce((a, b) => a + b, 0) || 1;
    let soma = 0; const quando = [0, ...trechos.map(t => Math.min(1, (soma += t) / total))]; quando[quando.length - 1] = 1;
    const tempo = { duration: Math.min(4200, Math.max(800, total / VELOCIDADE * 1000)), fill: 'backwards' };
    const vira = i => { const j = Math.min(i, pontos.length - 2); return pontos[j + 1][0] - pontos[j][0] < -4 ? 'scaleX(-1)' : 'scaleX(1)'; };
    anims = [bicho.animate(pontos.map(([x, y], i) => ({ transform: `translate(${x}px, ${y}px)`, offset: quando[i] })), tempo),
      bicho.firstElementChild.animate(pontos.map((_, i) => ({ transform: vira(i), offset: quando[i], easing: 'step-end' })), tempo)];
  };
  armar(); anims.forEach(a => a.pause());
  const olho = new IntersectionObserver(vistos => {
    if (!vistos.some(v => v.isIntersecting)) return;
    olho.disconnect(); guardar(id);
    anims.forEach(a => a.cancel()); armar(); // mede de novo: a página pode ter mudado de largura
    bicho.classList.add('andando');
    anims[0].onfinish = () => bicho.classList.remove('andando');
  }, { rootMargin: '0px 0px -12% 0px' });
  olho.observe(marco.querySelector('a, .marco-corpo'));
}
