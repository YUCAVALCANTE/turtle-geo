// Turtle.geo · ementa e páginas estáticas no Chromium: idioma, links para o jogo,
// celular sem rolagem lateral, movimento reduzido, páginas de aula e 404.
// Uso: node testes/e2e.js http://localhost:8765/   (servidor na raiz do repositório)
const { chromium, devices } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };

(async () => {
  const b = await chromium.launch();
  const p = await (await b.newContext({ locale: 'pt-BR' })).newPage();
  const erros = [];
  p.on('pageerror', e => erros.push(e.message));
  p.on('console', m => { if (m.type() === 'error' && !/Failed to load resource/.test(m.text())) erros.push(m.text()); });

  await p.goto(BASE + 'ementa/?lang=pt');
  ok(await p.locator('.voltar-cf').count() === 1, 'ementa sem "< Code Fauna"');
  ok((await p.textContent('#jornada h2')).includes('Quatro atos'), 'título da ementa em português');
  ok(await p.locator('a[href="../"]').count() >= 1, 'a ementa não leva ao jogo (../)');
  ok(await p.locator('.m-det').count() === 10, 'a ementa não lista os 10 mundos');
  await p.locator('.no').nth(4).click();
  ok(await p.locator('#mundo-05').isVisible(), 'tocar num mundo da ementa não abre a ficha dele');
  await p.click('[data-set-lang="en"]');
  ok((await p.textContent('#jornada h2')).includes('Four acts'), 'o botão de idioma não traduziu a ementa');
  ok(await p.evaluate(() => document.documentElement.lang) === 'en', 'lang do documento não mudou');

  // celular
  const m = await (await b.newContext({ ...devices['iPhone 13'] })).newPage();
  for (const u of ['ementa/', '', 'aulas/haversine-python/']) {
    await m.goto(BASE + u); await m.waitForTimeout(500);
    ok(await m.evaluate(() => document.documentElement.scrollWidth <= document.documentElement.clientWidth), `rolagem lateral no celular em /${u}`);
  }
  // movimento reduzido: nada anima
  const r = await (await b.newContext({ reducedMotion: 'reduce' })).newPage();
  await r.goto(BASE + 'ementa/'); await r.waitForTimeout(300);
  ok(await r.evaluate(() => matchMedia('(prefers-reduced-motion: reduce)').matches && !document.getAnimations().some(a => a.playState === 'running')), 'ementa não pausou as animações com movimento reduzido');
  await r.goto(BASE); await r.waitForSelector('.capa-cartela');
  ok(await r.evaluate(() => document.documentElement.classList.contains('sem-movimento')), 'jogo não respeitou movimento reduzido');
  // aulas
  await p.goto(BASE + 'aulas/haversine-python/');
  ok(await p.locator('a[href="../../#/licao/m02-2"]').count() >= 1, 'a aula não leva à lição no jogo');
  ok(await p.locator('script[type="application/ld+json"]').count() === 1, 'a aula não tem JSON-LD');
  ok(!erros.length, 'erros no console: ' + erros.join(' | '));
  await p.goto(BASE + 'aulas/');
  ok(await p.locator('.mundo li a').count() === 40, 'o índice não lista as 40 aulas');
  // 404 (usa caminhos absolutos /turtle-geo/, que só existem no GitHub Pages: por isso fica fora da conferência do console)
  await p.goto(BASE + '404.html');
  ok(await p.locator('a[href="/turtle-geo/"]').count() >= 1, 'a 404 não leva ao jogo');
  await b.close();
  console.log(`${oks} conferências ok, ${falhas} falharam`);
  process.exit(falhas ? 1 : 0);
})();
