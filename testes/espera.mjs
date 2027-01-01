// O gesto de quem espera (js/jogo/espera.js): aparece com a pessoa parada, some sozinho, para na terceira vez,
// não aparece enquanto ela mexe na tela, com uma janela aberta nem para quem pede menos movimento.
// Uso: node testes/espera.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';

const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let oks = 0, falhas = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const b = await chromium.launch();
async function abrir(ms, opcoes = {}) {
  const p = await (await b.newContext({ locale: 'pt-BR', ...opcoes })).newPage();
  await p.addInitScript(ms => {
    window.ESPERA_MS = ms; window.OIS = 0;
    addEventListener('DOMContentLoaded', () => new MutationObserver(l => l.forEach(m => m.addedNodes.forEach(n => { if (n.classList?.contains('oi')) window.OIS++; }))).observe(document.body, { childList: true, subtree: true }));
  }, ms);
  await p.goto(`${BASE}#/licao/m01-1`); await p.locator('.cartao-ideia').waitFor();
  return p;
}
await Promise.all([
  (async () => {
    const p = await abrir(700);
    await p.locator('.oi').waitFor({ timeout: 5000 }); ok(await p.locator('.oi').textContent() === 'Oi!', 'o bicho diz oi');
    ok(await p.locator('.oi').getAttribute('aria-hidden') === 'true', 'o leitor de tela não é interrompido');
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'o gesto não cria rolagem lateral');
    await p.waitForTimeout(9500); ok(await p.evaluate(() => window.OIS) === 3, `três gestos e para (${await p.evaluate(() => window.OIS)})`);
    ok(await p.locator('.oi, .acena').count() === 0, 'o gesto some sozinho');
  })(),
  (async () => {
    const p = await abrir(4000); await p.keyboard.press('Shift'); await p.evaluate(() => { window.OIS = 0; });
    for (let i = 0; i < 11; i++) { await p.keyboard.press('Shift'); await p.waitForTimeout(550); }
    ok(await p.evaluate(() => window.OIS) === 0, 'quem está mexendo na tela não vê o gesto');
    await p.evaluate(() => { const d = document.createElement('dialog'); document.body.append(d); d.showModal(); window.OIS = 0; });
    await p.waitForTimeout(5000); ok(await p.evaluate(() => window.OIS) === 0, 'com uma janela aberta, nada de gesto');
  })(),
  (async () => { const p = await abrir(400, { reducedMotion: 'reduce' }); await p.waitForTimeout(2500); ok(await p.evaluate(() => window.OIS) === 0, 'com movimento reduzido, nada de gesto'); })(),
]);
// o botão de começar aparece sem rolar a página, no computador e no celular
for (const viewport of [{ width: 1366, height: 768 }, { width: 390, height: 844 }]) {
  const p = await (await b.newContext({ locale: 'pt-BR', viewport, reducedMotion: 'reduce' })).newPage(); await p.goto(BASE);
  const botao = p.locator('a.btn.primario.grande, .capa a.btn').first(); await botao.waitFor(); const c = await botao.boundingBox();
  ok(c.y + c.height <= viewport.height, `botão de começar na primeira tela em ${viewport.width}x${viewport.height} (termina em ${Math.round(c.y + c.height)})`);
}
// o bicho anda no mapa: da lição de antes até a de agora, uma vez só, quando ela aparece na tela
{
  const { mundos } = await (await fetch(`${BASE}conteudo/jogo/mundos.json`)).json();
  const ordem = mundos.filter(m => m.jogavel !== false).flatMap(m => [...m.licoes, m.desafio]);
  const mapa = async (feitas, antes, opcoes = {}) => {
    const p = await (await b.newContext({ locale: 'pt-BR', viewport: { width: 1280, height: 800 }, ...opcoes })).newPage();
    const licoes = Object.fromEntries(ordem.slice(0, feitas).map(id => [id, { concluida: true, concluidaEm: Date.now(), passo: 0 }]));
    await p.addInitScript(([licoes, antes]) => {
      if (localStorage.getItem('turtle-geo-caminho')) return;
      localStorage.setItem('turtle-geo:v1', JSON.stringify({ v: 1, ajustes: {}, licoes, xp: 100, dias: [], meta: { porSemana: 3 }, revisao: {}, revisoes: [], previsoes: [], diagnostico: null, antesVisto: true }));
      localStorage.setItem('turtle-geo-caminho', antes);
    }, [licoes, ordem[antes]]);
    await p.goto(BASE); await p.locator('.marco.atual').waitFor({ state: 'attached' }); return p;
  };
  const guardado = p => p.evaluate(() => localStorage.getItem('turtle-geo-caminho'));
  const anda = p => p.evaluate(() => document.querySelectorAll('.marco-anda.andando').length);
  for (const [feitas, antes, oque] of [[2, 1, 'da lição de antes'], [mundos[0].licoes.length + 1, mundos[0].licoes.length, 'de um mundo para o outro']]) for (const viewport of [{ width: 1280, height: 800 }, { width: 390, height: 844 }]) {
    const p = await mapa(feitas, antes, { viewport }); await p.waitForTimeout(300);
    ok(await anda(p) === 0 && await guardado(p) === ordem[antes], `${oque}: espera a lição aparecer na tela (${viewport.width})`);
    await p.locator('.marco.atual > a').evaluate(e => e.scrollIntoView({ block: 'center' })); await p.locator('.marco-anda.andando').waitFor({ timeout: 3000 });
    const longe = await p.evaluate(() => { const m = new DOMMatrix(getComputedStyle(document.querySelector('.marco-anda')).transform); return Math.hypot(m.e, m.f); });
    ok(longe > 15, `${oque}: sai do lugar antigo (${Math.round(longe)} px, ${viewport.width})`);
    ok(await p.evaluate(() => document.documentElement.scrollWidth <= innerWidth), `${oque}: sem rolagem lateral (${viewport.width})`);
    await p.waitForFunction(() => !document.querySelector('.marco-anda.andando'), null, { timeout: 8000 });
    ok(await guardado(p) === ordem[feitas], `${oque}: chega e guarda o lugar novo (${viewport.width})`);
    await p.reload(); await p.locator('.marco.atual > a').evaluate(e => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(500);
    ok(await anda(p) === 0, `${oque}: não repete (${viewport.width})`);
  }
  const p = await mapa(2, 1, { reducedMotion: 'reduce' }); await p.locator('.marco.atual > a').evaluate(e => e.scrollIntoView({ block: 'center' })); await p.waitForTimeout(500);
  ok(await anda(p) === 0 && await guardado(p) === ordem[2], 'com movimento reduzido, já aparece no lugar certo');
}
// a voz do bicho tem controle separado dos sons do jogo, e o botão do topo cala os dois
{
  const p = await (await b.newContext({ locale: 'pt-BR', viewport: { width: 1280, height: 800 } })).newPage(); const erros = []; p.on('pageerror', e => erros.push(e.message));
  await p.addInitScript(() => { window.TOQUES = 0; const o = OscillatorNode.prototype.start, s = AudioBufferSourceNode.prototype.start; OscillatorNode.prototype.start = function (...x) { window.TOQUES++; return o.apply(this, x); }; AudioBufferSourceNode.prototype.start = function (...x) { window.TOQUES++; return s.apply(this, x); }; });
  await p.goto(BASE); const bichinho = p.locator('.capa-turtle'); await bichinho.waitFor();
  const toca = async () => { await p.waitForTimeout(950); await p.evaluate(() => { window.TOQUES = 0; }); await bichinho.dispatchEvent('click'); return p.evaluate(() => window.TOQUES); };
  const guardado = () => p.evaluate(() => { const a = JSON.parse(localStorage.getItem('turtle-geo:v1')).ajustes; return [a.sons, a.somBicho].join(); });
  ok(await toca() > 0, 'clicar no bicho faz ele falar');
  const topo = p.locator('.controles button[aria-pressed]').first(); await topo.click();
  ok(await toca() === 0 && await guardado() === 'false,false', 'o botão do topo cala tudo');
  await p.getByRole('button', { name: 'Ajustes' }).first().click(); await p.getByLabel('Som do bicho').check(); await p.keyboard.press('Escape');
  ok(await toca() > 0 && await guardado() === 'false,true', 'só o som do bicho ligado');
  ok(await topo.getAttribute('aria-pressed') === 'true', 'com um dos dois ligado, o botão do topo mostra som');
  ok(!erros.length, `sem erro na página ${erros}`);
}
// o bicho olha para a opção marcada, trabalha enquanto o código roda, e a conquista nova entra com o gesto do jogo
{
  const gestos = (p, id) => p.evaluate(id => document.getAnimations().filter(a => a.id === id).length, id);
  const marca = p => p.evaluate(() => { const o = document.createElement('label'); o.innerHTML = '<input type="radio">'; document.querySelector('main').append(o); o.firstChild.click(); });
  const nova = p => p.evaluate(async () => { const { avisoNovas, CONQUISTAS } = await import('./js/jogo/conquistas.js'); const el = avisoNovas(CONQUISTAS.slice(0, 2)); el.id = 'nova'; document.querySelector('main').append(el); return el.getAnimations({ subtree: true }).length; });
  const p = await abrir(60000); await p.waitForTimeout(600); p.on('pageerror', e => ok(false, e.message));
  await marca(p); ok(await gestos(p, 'olha') === 1, 'o bicho olha para a opção marcada');
  ok(await p.waitForFunction(() => !document.getAnimations().some(a => a.id === 'olha'), null, { timeout: 5000 }).then(() => true, () => false), 'e volta ao normal'); // em volta do próprio corpo: o bicho se inclina, mas não sai do lugar
  await marca(p); await p.waitForFunction(() => document.getAnimations().some(a => a.id === 'olha'), null, { timeout: 3000 }).catch(() => {});
  ok(await p.evaluate(() => { const a = document.getAnimations().find(a => a.id === 'olha'); if (!a) return false; const e = a.effect.target, meio = () => { const r = e.getBoundingClientRect(); return r.left + r.width / 2; }; a.pause(); a.currentTime = 0; const m = meio(); a.currentTime = 500; const d = Math.abs(meio() - m) / e.getBoundingClientRect().width; a.cancel(); return d < 0.2; }), 'sem sair do lugar');
  const trabalha = await p.evaluate(async () => { const { trabalhando } = await import('./js/jogo/espera.js'); const conta = () => document.getAnimations().filter(a => a.id === 'trabalha').length; let fim; const r = trabalhando(new Promise(f => { fim = f; })); const durante = conta(); fim(7); return [durante, await r, await new Promise(f => setTimeout(() => f(conta()), 50))]; });
  ok(String(trabalha) === '1,7,0', `trabalha enquanto o código roda e para quando ele responde (${trabalha})`);
  ok(await nova(p) > 0, 'a conquista nova entra com o gesto dela');
  ok(await p.waitForFunction(() => document.getElementById('nova').getAnimations({ subtree: true }).every(a => a.playState === 'finished'), null, { timeout: 9000 }).then(() => true, () => false), 'uma vez só');
  const q = await abrir(60000, { reducedMotion: 'reduce' }); await marca(q); ok(await gestos(q, 'olha') === 0 && await nova(q) === 0, 'com movimento reduzido, nada se mexe');
}
await b.close();
console.log(`${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
