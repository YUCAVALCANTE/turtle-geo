// Auditoria automática de acessibilidade do Turtle.geo com axe-core (regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas),
// no computador, num celular emulado e em 320 px, em todas as telas: início, mapa, lição, cada tipo de bancada, missão de
// código (editor, saída e erro), projeto final, revisão, caderno, coleção, diagnóstico, certificado, ajustes, conta, ementa,
// aulas e 404, em português e com uma passada em inglês. Confere também rolagem horizontal (reflow), alvos de toque menores
// que 24 px e foco escondido atrás da faixa de baixo (WCAG 2.4.11). Não substitui teste com leitor de tela nem com pessoas.
//
// Uso, com o site servido localmente (python3 -m http.server 8765):
//   npm i --no-save playwright axe-core
//   node testes/acessibilidade.mjs [http://localhost:8765/]      TELA=celular audita só um tamanho
import { createRequire } from 'node:module';
import { readFileSync } from 'node:fs';
const require = createRequire(import.meta.url);
const { chromium, devices } = require('playwright');
const AXE = readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = new URL('..', import.meta.url);
const ler = c => JSON.parse(readFileSync(new URL('conteudo/jogo/' + c, RAIZ), 'utf8'));
const MUNDOS = ler('mundos.json').mundos;
const IDS = MUNDOS.flatMap(m => [...m.licoes, m.desafio]);
const DEF = Object.fromEntries(MUNDOS.flatMap(m => ler(`mundo-${m.numero}.json`)).map(d => [d.id, d]));

// Estado com as lições antes de "ate" concluídas, e a lição "id" aberta no passo "passo"
function estado({ ate = 0, id = null, passo = 0, xp = 0 } = {}) {
  const licoes = {};
  IDS.slice(0, ate).forEach(i => { licoes[i] = { concluida: true, concluidaEm: Date.now() - 3 * 864e5, passo: 0 }; });
  if (id) licoes[id] = { ...(licoes[id] || {}), concluida: !!licoes[id]?.concluida, passo };
  const hoje = Math.floor((Date.now() - new Date().getTimezoneOffset() * 60000) / 86400000);
  return { v: 1, ajustes: { idioma: 'pt', sons: false, metricas: false }, licoes, xp, dias: [hoje - 1, hoje], meta: { porSemana: 3 }, revisao: {}, revisoes: [], previsoes: [{ id: 'x', conf: 3, certa: false }], diagnostico: null, antesVisto: true };
}
// Onde está, em cada lição, o primeiro exercício de um tipo de bancada
function achar(tipo) {
  for (const [k, id] of IDS.entries()) {
    const d = DEF[id];
    const j = d.exercicios.findIndex(e => (e.tipo === 'bancada' ? e.bancada.tipo : e.tipo) === tipo);
    if (j >= 0) return { ate: k, id, passo: (d.cartoes || []).length + j, ex: d.exercicios[j] };
  }
  throw new Error('sem exercício do tipo ' + tipo);
}

let problemas = 0;
async function auditar(p, nome) {
  await p.waitForTimeout(350);
  await p.addScriptTag({ content: AXE });
  const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } }))
    .violations
    // o axe conta como pequeno o alvo que a beira da tela ou a faixa fixa de baixo cobre em parte: nesse caso vale o tamanho real
    .map(x => (x.id !== 'target-size' ? x : { ...x, nodes: x.nodes.filter(n => {
      const r = document.querySelector(n.target.at(-1)).getBoundingClientRect(), chao = Math.min(innerHeight, document.querySelector('.foco-rodape')?.getBoundingClientRect().top ?? innerHeight) - 40;
      return r.bottom < chao || r.width < 24 || r.height < 24;
    }) })).filter(x => x.nodes.length)
    .map(x => `${x.impact} ${x.id}: ${x.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', ')}`));
  const sobra = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
  const largos = sobra > 0 ? await p.evaluate(() => [...document.querySelectorAll('body *')].filter(e => e.getBoundingClientRect().right > innerWidth + 1).slice(0, 4).map(e => `${e.tagName}.${e.className?.baseVal ?? e.className} ${Math.round(e.getBoundingClientRect().right)}`).join(' | ')) : '';
  const pequenos = await p.evaluate(() => [...document.querySelectorAll('button,a,summary,input,select')].filter(e => {
    const r = e.getBoundingClientRect(); const st = getComputedStyle(e);
    if (st.visibility === 'hidden' || r.width === 0 || e.closest('[hidden],.visualmente-oculto')) return false;
    if (e.type === 'radio' || e.type === 'checkbox') return false; // o alvo é o rótulo inteiro, que tem 44 px
    return (r.width < 24 || r.height < 24) && !e.closest('p, li:not(.trilha-item):not(.gb), td, dd');
  }).map(e => { const r = e.getBoundingClientRect(); return (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 30) + ` (${Math.round(r.width)}×${Math.round(r.height)})`; }));
  const erros = [...v, ...(sobra > 0 ? [`rolagem horizontal de ${sobra}px: ${largos}`] : []), ...pequenos.map(x => `alvo menor que 24px: ${x}`)];
  problemas += erros.length;
  console.log(`${erros.length ? '✗' : '✓'} ${nome}`); erros.forEach(e => console.log('    ' + e));
}

// WCAG 2.4.11: andando com Tab, o elemento focado não pode ficar inteiro atrás da faixa de baixo nem do topo
async function focoVisivel(p, nome) {
  const ruins = [];
  for (let k = 0; k < 25; k++) {
    await p.keyboard.press('Tab');
    const r = await p.evaluate(() => {
      const e = document.activeElement; if (!e || e === document.body) return null;
      const q = e.getBoundingClientRect(), x = Math.max(1, Math.min(innerWidth - 2, q.left + q.width / 2));
      const ys = [q.top + 3, q.top + q.height / 2, q.bottom - 3].filter(y => y > 0 && y < innerHeight);
      const visto = ys.some(y => { const a = document.elementFromPoint(x, y); return a && (e.contains(a) || a.contains(e) || a.closest('label')?.contains(e)); });
      return visto ? null : (e.textContent || e.getAttribute('aria-label') || e.tagName).trim().slice(0, 40);
    });
    if (r) ruins.push(r);
  }
  problemas += ruins.length;
  console.log(`${ruins.length ? '✗' : '✓'} ${nome}: foco sempre à vista`); ruins.forEach(x => console.log('    foco coberto: ' + x));
}

const b = await chromium.launch();
const TELAS = [['computador', { viewport: { width: 1280, height: 800 } }], ['celular', devices['iPhone 13']], ['320', { viewport: { width: 320, height: 640 }, hasTouch: true }]].filter(x => !process.env.TELA || x[0] === process.env.TELA);
for (const [modo, opts] of TELAS) {
  console.log(`\n== ${modo}`);
  const ctx = await b.newContext({ ...opts, locale: 'pt-BR', bypassCSP: true }); // o axe entra como script injetado
  const p = await ctx.newPage();
  const abrir = async (hash, st) => {
    await p.goto(BASE + '?lang=pt');
    await p.evaluate(s => { localStorage.clear(); if (s) localStorage.setItem('turtle-geo:v1', JSON.stringify(s)); }, st || null);
    await p.goto('about:blank');
    await p.goto(BASE + '?lang=pt' + hash);
    await p.waitForSelector('#app > *:not(.vazio)');
  };

  await abrir('#/'); await auditar(p, 'início (primeira visita)');
  await abrir('#/', estado({ ate: 7, xp: 180 })); await auditar(p, 'início com progresso e mapa');
  await p.click('.ajustes-btn, .controles .botao-icone[aria-label="Ajustes"]'); await auditar(p, 'ajustes'); await p.keyboard.press('Escape');
  await p.click('.conta-btn'); await auditar(p, 'janela de entrar'); await p.keyboard.press('Escape');

  // lição: cartão, escolha com retorno de erro, pistas e "Revisar conceito"
  await abrir(`#/licao/${IDS[0]}`, estado()); await auditar(p, 'lição: cartão da ideia');
  const esc = achar('escolha');
  await abrir(`#/licao/${esc.id}`, estado(esc));
  await p.locator('.opcao').nth(esc.ex.opcoes.findIndex(o => !o.ok)).click(); await auditar(p, 'lição: escolha marcada');
  await p.click('.foco-btn'); await auditar(p, 'lição: retorno de resposta errada');
  const num = achar('numero');
  await abrir(`#/licao/${num.id}`, estado(num));
  await p.getByRole('button', { name: /Ver pista/ }).click(); await p.getByRole('button', { name: /Ver pista/ }).click();
  await auditar(p, 'lição: número com pistas abertas');
  await p.getByRole('button', { name: 'Revisar conceito' }).click(); await auditar(p, 'lição: janela "Revisar conceito"'); await p.keyboard.press('Escape');

  for (const tipo of ['pino', 'ordenar', 'classificar', 'vertices', 'camadas', 'raio', 'comparar', 'rota', 'corte']) {
    const a = achar(tipo);
    await abrir(`#/licao/${a.id}`, estado(a));
    if (a.ex.previsao) {
      await auditar(p, `bancada ${tipo}: previsão`);
      await p.locator('.pv-op input').first().check(); await p.locator('.pv-conf input').nth(2).check(); await p.click('.foco-btn');
      await p.waitForSelector('.bancada');
    }
    await auditar(p, `bancada ${tipo}`);
    await focoVisivel(p, `bancada ${tipo}`);
  }

  // missão de código, sem baixar o Python: o editor, os dados abertos, a falta de conexão e a solução comentada
  await p.route('https://cdn.jsdelivr.net/**', q => q.abort());
  const cod = achar('codigo');
  await abrir(`#/licao/${cod.id}`, estado(cod)); await auditar(p, 'missão de código'); await focoVisivel(p, 'missão de código');
  const comDados = IDS.find(id => DEF[id].exercicios.some(e => e.tipo === 'codigo' && e.arquivos && !e.semMapa)), jd = DEF[comDados].exercicios.findIndex(e => e.tipo === 'codigo' && e.arquivos);
  await abrir(`#/licao/${comDados}`, estado({ ate: IDS.indexOf(comDados), id: comDados, passo: (DEF[comDados].cartoes || []).length + jd }));
  await p.locator('.ficha-dados summary').click(); await auditar(p, 'missão de código: dados abertos');
  await p.locator('.foco textarea').fill(DEF[comDados].exercicios[jd].solucao.pt); await p.click('.foco-btn'); await p.waitForSelector('.foco-rodape.nao'); await auditar(p, 'missão de código: Python sem conexão');
  await p.locator('.foco-retorno .btn').click(); await auditar(p, 'missão de código: solução comentada');

  // fim de lição: abre no último exercício (escolha ou número) e responde certo
  const ultimo = IDS.find(id => ['escolha', 'numero'].includes(DEF[id].exercicios.at(-1).tipo));
  const dU = DEF[ultimo], k = IDS.indexOf(ultimo), exU = dU.exercicios.at(-1);
  await abrir(`#/licao/${ultimo}`, estado({ ate: k, id: ultimo, passo: (dU.cartoes || []).length + dU.exercicios.length - 1 }));
  if (exU.tipo === 'escolha') await p.locator('.opcao').nth(exU.opcoes.findIndex(o => o.ok)).click(); else await p.fill('.campo-num', String(exU.valor));
  await p.click('.foco-btn'); await auditar(p, 'lição: retorno de resposta certa');
  await p.click('.foco-btn'); await p.waitForSelector('.fim-licao'); await auditar(p, 'fim de lição');

  await abrir('#/revisao', estado({ ate: 10 })); await auditar(p, 'revisão');
  await abrir('#/caderno', estado({ ate: 10 })); await auditar(p, 'caderno de conceitos');
  await abrir('#/caderno', estado()); await auditar(p, 'caderno vazio');
  await abrir('#/colecao', estado({ ate: 10 })); await auditar(p, 'coleção');
  await abrir('#/diagnostico', estado()); await auditar(p, 'diagnóstico: escolha do mundo');
  await abrir('#/diagnostico/03', estado()); await auditar(p, 'diagnóstico: pergunta');
  await abrir('#/certificado', estado({ ate: 5 })); await auditar(p, 'certificado incompleto');
  await abrir('#/certificado', estado({ ate: IDS.length })); await auditar(p, 'certificado');
  await abrir('#/revisao', estado()); await auditar(p, 'revisão vazia');

  await p.goto(BASE + '?lang=en#/'); await p.waitForSelector('.capa-cartela'); await auditar(p, 'início em inglês');
  await p.goto('about:blank'); await p.goto(BASE + `?lang=en#/licao/${IDS[0]}`); await p.waitForSelector('.foco'); await auditar(p, 'lição em inglês');
  await p.goto(BASE + 'ementa/?lang=pt');
  // a ementa revela os blocos ao rolar: passa por todos antes de auditar
  await p.evaluate(async () => { for (let y = 0; y < document.body.scrollHeight; y += 500) { scrollTo(0, y); await new Promise(r => setTimeout(r, 60)); } scrollTo(0, 0); });
  await p.waitForTimeout(800);
  await auditar(p, 'ementa');
  await p.goto(BASE + 'aulas/haversine-python/'); await auditar(p, 'página de aula');
  await p.goto(BASE + 'aulas/'); await auditar(p, 'índice das aulas');
  await p.route('**/turtle-geo/**', q => { const u = new URL(q.request().url()); return q.continue({ url: BASE + u.pathname.replace('/turtle-geo/', '') }); });
  await p.goto(BASE + '404.html'); await auditar(p, 'página 404');
  await ctx.close();
}
await b.close();
console.log(problemas ? `\n${problemas} problema(s) de acessibilidade` : '\nNenhum problema de acessibilidade encontrado.');
process.exit(problemas ? 1 : 0);
