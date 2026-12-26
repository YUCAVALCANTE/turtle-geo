// Turtle.geo · o nível avançado (Mar Alto) no navegador, com o Python de verdade:
// 1) um navegador joga as 13 missões até o fim com as soluções do conteúdo, erra de propósito e confere rascunho e retomada;
// 2) o progresso antigo (zerado, no meio, completo) abre igual, e certificado, carimbos e percentual não mudam com o avançado;
// 3) a conta junta a chave `avancado` dos dois lados (Supabase simulado, nenhuma requisição real);
// 4) as alternativas certas não seguem padrão; 5) axe (WCAG 2.2 AA), rolagem lateral e teclado, no computador, celular e 320 px.
// Uso: node testes/mar_alto.mjs http://localhost:8765/   (servidor na raiz do repositório; precisa de playwright e axe-core)
//   PYODIDE=/pasta usa uma cópia local do Pyodide · LINGUA=en joga em inglês · MISSOES=a03,a07 joga só essas · SO=jogar|estado|telas
import { createRequire } from 'module';
import fs from 'fs';
import path from 'path';
import { fileURLToPath } from 'url';

const require = createRequire(import.meta.url);
const { chromium } = require('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
const RAIZ = path.join(path.dirname(fileURLToPath(import.meta.url)), '..');
const LG = process.env.LINGUA || 'pt', SO = process.env.SO;
const ler = f => JSON.parse(fs.readFileSync(path.join(RAIZ, f), 'utf8'));
const MUNDOS = ler('conteudo/jogo/mundos.json').mundos, IDS = MUNDOS.flatMap(m => [...m.licoes, m.desafio]);
const INDICE = ler('conteudo/avancado/indice.json'), AV = INDICE.missoes.map(m => m.id);
const DEF = Object.fromEntries(AV.map(id => [id, ler(`conteudo/avancado/${id}.json`)]));
const EX = Object.fromEntries(Object.values(DEF).flatMap(d => d.exercicios.map(e => [e.id, e])));
const T = (pt, en) => (LG === 'en' ? en : pt), tx = o => (o && typeof o === 'object' && 'pt' in o ? o[LG] : o);

let falhas = 0, oks = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const erros = [];
const b = await chromium.launch();
const feitas = ids => Object.fromEntries(ids.map(id => [id, { concluida: true, concluidaEm: 1735000000000, passo: 0 }]));
// progresso como o jogo gravava antes do Mar Alto: sem a chave `avancado`
const antigo = (n, mais = {}) => ({ v: 1, ajustes: { idioma: LG, sons: false, metricas: false, animacoes: false }, licoes: feitas(IDS.slice(0, n)), xp: n * 12, dias: [], meta: { porSemana: 0 }, revisao: {}, revisoes: [], previsoes: [], diagnostico: null, antesVisto: n > 0, ...mais });
const guardado = p => p.evaluate(() => JSON.parse(localStorage.getItem('turtle-geo:v1')));

async function pagina(estado, opts = {}) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 800 }, locale: 'pt-BR', ...opts });
  if (process.env.PYODIDE) await ctx.route('https://cdn.jsdelivr.net/**', r => {
    const f = path.join(process.env.PYODIDE, r.request().url().split('/').pop());
    const tipo = { js: 'text/javascript', wasm: 'application/wasm', json: 'application/json' }[f.split('.').pop()] || 'application/octet-stream';
    return fs.existsSync(f) ? r.fulfill({ path: f, contentType: tipo, headers: { 'access-control-allow-origin': '*' } }) : r.abort();
  });
  if (estado) await ctx.addInitScript(e => { if (location.protocol !== 'about:' && !localStorage.getItem('turtle-geo:v1')) localStorage.setItem('turtle-geo:v1', JSON.stringify(e)); }, estado);
  const p = await ctx.newPage();
  // a03.5 derruba o GEOS de propósito, e o Pyodide avisa no console: só nessa hora a conferência se cala
  p.on('console', m => { if (m.type() === 'error' && !p.provocando && !/Failed to load resource/.test(m.text())) erros.push(m.text()); });
  p.on('response', r => { if (r.status() >= 400 && !new URL(r.url()).pathname.startsWith('/code-fauna/')) erros.push(`${r.status()} ${r.url()}`); });
  p.on('pageerror', e => erros.push('PAGEERROR ' + e.message));
  return p;
}
const ir = async (p, rota, sel) => { await p.goto('about:blank'); await p.goto(`${BASE}?lang=${LG}#/${rota}`); await p.waitForSelector(sel, { state: 'attached' }); };

// ---------- 1. as missões ----------
const rodarCodigo = async (p, codigo) => {
  await p.locator('.foco textarea').fill(codigo); await p.locator('.foco-btn').first().click();
  await p.locator('.foco-rodape.ok, .foco-rodape.nao').waitFor({ timeout: 120000 });
  return await p.locator('.foco-rodape.ok').count() > 0;
};
async function jogar(p, id) {
  await ir(p, `mar-alto/${id}`, '.foco-btn');
  const btn = p.locator('.foco-btn').first(); let testouErro = false;
  for (let g = 0; g < 40; g++) {
    if (await p.locator('.fim-licao').count()) return true;
    const rot = (await btn.textContent()).trim();
    if (await btn.isVisible() && [T('Entendi', 'Got it'), T('Continuar', 'Continue')].includes(rot)) { await btn.click(); await p.waitForTimeout(40); continue; }
    const ex = EX[await p.locator('.exercicio').getAttribute('data-ex')];
    if (ex.tipo === 'escolha') { await p.locator('.opcao').nth(ex.opcoes.findIndex(o => o.ok)).click(); await btn.click(); }
    else if (ex.tipo === 'numero') { await p.locator('.campo-num').fill(LG === 'pt' ? String(ex.valor).replace('.', ',') : String(ex.valor)); await btn.click(); }
    else if (ex.tipo === 'bancada') { for (const [i, it] of ex.bancada.itens.entries()) await p.locator('.cl-item').nth(i).locator(`input[value="${it.certa}"]`).check(); await p.locator('.foco-acoes .foco-btn:visible').click(); }
    else {
      if (!testouErro) { // o código inicial não passa, e o rascunho sobrevive a sair e voltar
        testouErro = true;
        ok(!(await rodarCodigo(p, tx(ex.base) + '\n# rascunho\n')), `${ex.id}: o código inicial passou`);
        ok((await p.locator('.foco-retorno').innerText()).length > 30, `${ex.id}: errou sem explicação`);
        if (/^def /m.test(tx(ex.base))) { // uma função que estoura só nos testes escondidos é erro da pessoa, não falta de Python
          const nome = tx(ex.solucao).match(/^def (\w+)/m)[1];
          ok(!(await rodarCodigo(p, `def ${nome}(*a, **k):\n    raise ValueError("de propósito")\n# rascunho\n`)), `${ex.id}: função que estoura passou`);
          ok(!/O Python não abriu|Python did not open/.test(await p.locator('.foco-retorno').innerText()), `${ex.id}: erro da pessoa virou falha do Python`);
        }
        await ir(p, `mar-alto/${id}`, '.foco textarea');
        ok((await p.locator('.foco textarea').inputValue()).includes('# rascunho'), `${ex.id}: o rascunho se perdeu ao recarregar`);
      }
      if (ex.id === 'a03.5') { // unir sem consertar derruba o GEOS no navegador: vira erro explicado, e a tentativa seguinte roda
        p.provocando = true;
        ok(!(await rodarCodigo(p, tx(ex.solucao).replace(/^    return unary_union.*$/m, '    return g'))), 'a03.5: unir sem consertar passou');
        const msg = await p.locator('.foco-retorno').innerText();
        ok(/forma inválida|invalid shape/i.test(msg), `a03.5: o erro do GEOS não foi explicado: ${msg.slice(0, 120)}`);
        p.provocando = false;
      }
      const passou = await rodarCodigo(p, tx(ex.solucao));
      ok(passou, `${ex.id}: a solução não passou: ${passou ? '' : (await p.locator('.foco-retorno').innerText()).slice(0, 240)}`);
      if (!passou) return false;
      if (!ex.semMapa && /imprimir\(|desenhar\(/.test(ex.solucao.pt)) ok(await p.locator('.mapa-missao svg .m-camada, .mapa-missao svg .m-pixel').count() > 0, `${ex.id}: o mapa ficou vazio`);
    }
    await p.waitForTimeout(80);
  }
  return false;
}
if (!SO || SO === 'jogar') {
  const fila = AV.filter(id => !process.env.MISSOES || process.env.MISSOES.split(',').includes(id));
  await Promise.all([0, 1].map(async () => {
    for (let id; (id = fila.shift());) {
      const p = await pagina(antigo(50)), t0 = Date.now();
      try {
        ok(await jogar(p, id), `${id}: a missão não terminou`);
        const st = await guardado(p);
        ok(st.avancado[id]?.concluida && !st.licoes[id], `${id}: a conclusão não ficou na gaveta do avançado`);
        ok(st.xp > 600, `${id}: não deu XP`);
        if (DEF[id].projeto) {
          ok(/100/.test(await p.locator('.rubrica caption').innerText()), 'a nota do projeto aberto não apareceu');
          for (const [k, nome] of [T('carta.py', 'chart.py'), T('mapa.svg', 'map.svg'), 'README.md'].entries()) {
            const [dl] = await Promise.all([p.waitForEvent('download'), p.locator('.atlas-arquivos .btn').nth(k).click()]);
            const txt = fs.readFileSync(await dl.path(), 'utf8');
            ok(dl.suggestedFilename() === nome && txt.length > 200 && !/undefined/.test(txt), `arquivo da carta: ${dl.suggestedFilename()}`);
          }
        }
        await p.locator('.foco-btn').first().click(); await p.waitForSelector('.mar-alto');
        ok(await p.locator('.ilha.feita').count() === 1, `${id}: a ilha não ficou marcada como visitada`);
        console.log(`  ✓ ${id} (${Math.round((Date.now() - t0) / 1000)} s)`);
      } catch (e) { ok(false, `${id}: ${e.message.split('\n')[0]}`); }
      await p.context().close();
    }
  }));
}

// ---------- 2, 3 e 4. progresso antigo, certificado, conta e respostas ----------
if (!SO || SO === 'estado') {
  const retrato = async p => {
    await ir(p, '', '.capa-cartela');
    const capa = (await p.locator('.capa-cartela').innerText()).replace(/\s+/g, ' '), marcos = await p.locator('.marcos a').count(), cert = await p.locator('.faixa-cert').count();
    await ir(p, 'colecao', '.conq-lista'); const col = (await p.locator('.conq-lista').innerText()).replace(/\s+/g, ' ');
    await ir(p, 'certificado', '#app h1'); const certTxt = await p.locator('.certificado').count();
    return JSON.stringify({ capa, marcos, cert, col, certTxt });
  };
  const abrem = n => INDICE.missoes.filter(m => { const w = MUNDOS.find(x => x.numero === m.mundo); return [...w.licoes, w.desafio].every(i => IDS.indexOf(i) < n); }).length;
  for (const n of [0, 27, 49, 50]) {
    const p = await pagina(antigo(n)), a = await retrato(p), st = await guardado(p);
    ok(Object.keys(st.licoes).filter(i => st.licoes[i].concluida).length === n && st.xp === n * 12, `progresso antigo com ${n}: mudou ao abrir`);
    await ir(p, 'mar-alto', '.mar-alto');
    ok(await p.locator('.ilha').count() === 13 && await p.locator('.ilha.livre').count() === abrem(n), `com ${n} lições deveriam abrir ${abrem(n)} ilhas`);
    if (n === 0) {
      ok(/Mundo 0?3|World 0?3/.test(await p.locator('.ma-ceu').innerText()), 'o lugar fechado não diz o que falta');
      await ir(p, '', '.garrafa'); ok(await p.locator('.noite a[href="#/mar-alto"]').count() === 1, 'quem está no zero não vê a entrada');
      await ir(p, 'mar-alto/a08', '.mar-alto'); ok(await p.locator('.foco').count() === 0, 'missão fechada abriu pelo endereço');
    }
    await p.context().close();
    const q = await pagina(antigo(n, { avancado: feitas(AV) })), c = await retrato(q);
    ok(a === c, `com ${n} lições, o avançado mexeu em capa, mapa, carimbos ou certificado:\n    ${a}\n    ${c}`);
    if (n < 50) ok(JSON.parse(c).certTxt === JSON.parse(a).certTxt && JSON.parse(c).cert === 0, `com ${n} lições e o avançado inteiro, o certificado abriu`);
    await q.context().close();
  }
  // a conta: a01 veio de outro aparelho, a03 é deste
  {
    const SB = 'https://mssudkzjvzbbdnlwnxso.supabase.co', agora = Math.floor(Date.now() / 1000), b64 = o => Buffer.from(JSON.stringify(o)).toString('base64url');
    const user = { id: '00000000-0000-4000-8000-000000000001', aud: 'authenticated', role: 'authenticated', email: 'teste@example.com', user_metadata: {}, app_metadata: { provider: 'github' } };
    const sessao = { access_token: `${b64({ alg: 'HS256', typ: 'JWT' })}.${b64({ sub: user.id, role: 'authenticated', exp: agora + 3600 })}.teste`, refresh_token: 'teste', token_type: 'bearer', expires_in: 3600, expires_at: agora + 3600, user };
    const ctx = await b.newContext(), nuvem = antigo(30, { avancado: { ...feitas(['a01']), a04: { concluida: false, passo: 5, pistas: 0 } } }), envios = [];
    await ctx.route(SB + '/**', r => {
      const q = r.request(), cors = { 'access-control-allow-origin': '*', 'access-control-allow-headers': '*', 'access-control-allow-methods': '*' };
      if (q.method() === 'OPTIONS') return r.fulfill({ status: 204, headers: cors });
      if (q.url().includes('/rest/v1/progresso_geo')) { if (q.method() === 'GET') return r.fulfill({ headers: cors, json: [{ dados: nuvem }] }); envios.push(q.postDataJSON()); return r.fulfill({ status: 201, headers: cors }); }
      return r.fulfill({ status: 404, headers: cors, json: {} });
    });
    await ctx.addInitScript(([s, e]) => { localStorage.setItem('sb-mssudkzjvzbbdnlwnxso-auth-token', s); localStorage.setItem('turtle-geo:v1', e); }, [JSON.stringify(sessao), JSON.stringify(antigo(27, { avancado: feitas(['a03']) }))]);
    const p = await ctx.newPage(); await p.goto(BASE); await p.locator('.conta-btn.dentro').first().waitFor({ timeout: 10000 }); await p.waitForTimeout(1500);
    const st = await guardado(p), env = [].concat(envios.at(-1) || {})[0]?.dados;
    ok(st.avancado?.a01?.concluida && st.avancado?.a03?.concluida && st.avancado?.a04?.passo === 5, 'a conta não juntou o avançado dos dois lados');
    ok(env?.avancado?.a01?.concluida && env?.avancado?.a03?.concluida, 'a nuvem não recebeu a chave avancado');
    ok(Object.keys(st.licoes).length === 30, 'a conta perdeu lições ao juntar');
    await ctx.close();
  }
  // a posição da resposta certa não entrega nada, e a certa não é sempre a mais longa
  const esc = Object.values(EX).filter(e => e.tipo === 'escolha'), pos = [0, 0, 0, 0, 0]; let longa = 0;
  for (const e of esc) {
    pos[e.opcoes.findIndex(o => o.ok)]++;
    ok(e.opcoes.filter(o => o.ok).length === 1 && e.opcoes.every(o => o.ok || o.fb), `${e.id}: falta explicar uma alternativa errada`);
    const t = e.opcoes.map(o => o.texto.pt.length); if (t[e.opcoes.findIndex(o => o.ok)] === Math.max(...t)) longa++;
  }
  ok(Math.max(...pos) <= Math.ceil(esc.length / 2), `respostas certas concentradas numa posição: ${pos}`);
  ok(longa <= esc.length / 2, `a certa é a mais longa em ${longa} de ${esc.length}`);
}

// ---------- 5. telas ----------
if (!SO || SO === 'telas') {
  const AXE = fs.readFileSync(require.resolve('axe-core/axe.min.js'), 'utf8');
  for (const [modo, opts] of [['computador', { viewport: { width: 1440, height: 900 } }], ['tablet', { viewport: { width: 768, height: 1024 } }], ['celular', { viewport: { width: 390, height: 844 }, hasTouch: true, isMobile: true }], ['320', { viewport: { width: 320, height: 640 }, hasTouch: true }]]) {
    const p = await pagina(antigo(41, { avancado: { ...feitas(['a01', 'a03']), a04: { concluida: false, passo: 5, pistas: 0 } } }), { ...opts, bypassCSP: true });
    const auditar = async nome => {
      await p.waitForTimeout(350); await p.addScriptTag({ content: AXE });
      const v = await p.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa', 'best-practice'] } })).violations.map(x => `${x.id}: ${x.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', ')}`));
      const sobra = await p.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      ok(!v.length && sobra <= 0, `${modo} · ${nome}: ${v.join(' | ')}${sobra > 0 ? ` rolagem lateral de ${sobra}px` : ''}`);
    };
    await ir(p, 'mar-alto', '.mar-alto'); await auditar('o lugar');
    ok(await p.locator('.marca-txt').isVisible(), `${modo}: o nome do jogo não aparece no topo`);
    ok(await p.evaluate(() => [...document.querySelectorAll('.topo a, .topo button, .ilha-resumo, .ma-placa')].every(e => { const r = e.getBoundingClientRect(); return !r.width || (r.left >= 0 && r.right <= document.documentElement.clientWidth + 1); })), `${modo}: algo do topo ou das ilhas passa da borda`);
    ok(await p.evaluate(() => innerWidth > 760 || document.querySelector('.ma-mar').offsetHeight / innerWidth < 13), `${modo}: o mar voltou a ficar comprido demais`);
    ok(await p.evaluate(() => !document.getAnimations().some(a => a.playState === 'running')), `${modo}: algo se mexe com as animações desligadas`);
    // teclado: Tab percorre as ilhas abertas, com foco à vista, e Enter entra
    await p.locator('.ma-abre .voltar').focus();
    const vistos = [];
    for (let k = 0; k < await p.locator('.ilha.livre a').count(); k++) {
      await p.keyboard.press('Tab');
      const f = await p.evaluate(() => { const e = document.activeElement, r = e.getBoundingClientRect(); return { href: e.getAttribute('href'), ok: r.bottom > 60 && r.top < innerHeight && getComputedStyle(e).outlineStyle !== 'none' }; });
      vistos.push(f.href); ok(f.ok, `${modo}: foco fora da vista em ${f.href}`);
    }
    ok(vistos.every(x => /mar-alto\/a\d\d/.test(x)), `${modo}: Tab não percorre as ilhas (${vistos})`);
    await p.keyboard.press('Enter'); await p.waitForSelector('.foco'); await auditar('cartão da missão');
    for (const id of ['a04', 'a12']) {
      const d = DEF[id], j = d.exercicios.findIndex(e => e.tipo === (id === 'a12' ? 'bancada' : 'codigo'));
      const q = await pagina(antigo(50, { avancado: { [id]: { concluida: false, passo: d.cartoes.length + j, pistas: 0 } } }), { ...opts, bypassCSP: true });
      await ir(q, `mar-alto/${id}`, '.exercicio'); await q.waitForTimeout(300);
      await q.addScriptTag({ content: AXE });
      const v = await q.evaluate(async () => (await axe.run(document, { runOnly: { type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21a', 'wcag21aa', 'wcag22aa'] } })).violations
        // o axe conta como pequeno o alvo que a faixa fixa de baixo cobre em parte: nesse caso vale o tamanho real
        .map(x => (x.id !== 'target-size' ? x : { ...x, nodes: x.nodes.filter(n => { const r = document.querySelector(n.target.at(-1)).getBoundingClientRect(); return r.bottom < document.querySelector('.foco-rodape').getBoundingClientRect().top - 40 || r.width < 24 || r.height < 24; }) }))
        .filter(x => x.nodes.length).map(x => `${x.id}: ${x.nodes.slice(0, 3).map(n => n.target.join(' ')).join(', ')}`));
      const sobra = await q.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth);
      ok(!v.length && sobra <= 0, `${modo} · ${id}: ${v.join(' | ')} sobra ${sobra}`);
      await q.context().close();
    }
    { // código que erra: a faixa de baixo é curta, o teste aparece junto da saída e o mapa vazio não ocupa a tela
      const d = DEF.a04, j = d.exercicios.findIndex(e => e.tipo === 'codigo');
      const q = await pagina(antigo(50, { avancado: { a04: { concluida: false, passo: d.cartoes.length + j, pistas: 0 } } }), opts);
      await ir(q, 'mar-alto/a04', '.foco textarea');
      ok(!(await rodarCodigo(q, tx(d.exercicios[j].base))), `${modo}: o código inicial passou`); await q.waitForTimeout(500);
      ok(await q.locator('.teste-falho').isVisible(), `${modo}: o teste que falhou não aparece junto da saída`);
      ok(await q.evaluate(() => document.querySelector('.foco-rodape').offsetHeight <= innerHeight * (innerHeight < 700 ? .5 : .4)), `${modo}: a faixa da resposta cobre a tela`);
      ok(await q.evaluate(() => { const m = document.querySelector('.mapa-missao'); return !m || !m.offsetHeight || !!m.querySelector('.m-camada, .m-pixel'); }), `${modo}: mapa vazio à mostra depois do erro`);
      await q.context().close();
    }
    await ir(p, '', '.garrafa'); await p.locator('.noite').scrollIntoViewIfNeeded(); await auditar('início com a noite');
    { // a noite não encobre as lições do último mundo, fechado ou aberto
      const livres = () => p.evaluate(() => { const n = document.querySelector('.noite').getBoundingClientRect().top + 24; return [...document.querySelectorAll('.atlas > li:last-child :is(.marco a, .marco-corpo, .cartela)')].every(e => { const r = e.getBoundingClientRect(); return !r.height || r.bottom <= n; }); });
      ok(await livres(), `${modo}: a noite encobre o último mundo`);
      const bt = p.locator('.atlas > li:last-child .so-m-bt'); if (await bt.isVisible()) { await bt.click(); ok(await livres(), `${modo}: a noite encobre as lições abertas do último mundo`); }
    }
    await ir(p, 'colecao', '.colecao-mar'); await auditar('coleção');
    await ir(p, 'caderno', '.caderno-mar .termos'); await auditar('caderno');
    if (modo === 'computador') for (const w of [320, 351, 360, 375, 390, 421, 481, 501, 600, 761]) { // o topo cabe em toda largura, sem encostar no nome
      await p.setViewportSize({ width: w, height: 800 });
      ok(await p.evaluate(() => { const r = s => document.querySelector(s).getBoundingClientRect(); return r('.controles').right <= innerWidth && r('.marca-txt').right <= r('.controles').left; }), `topo aperta em ${w}px`);
    }
    await p.context().close();
    console.log(`  ✓ telas: ${modo}`);
  }
}
ok(erros.length === 0, 'erros no console:\n    ' + [...new Set(erros)].join('\n    '));
await b.close();
console.log(`\nMar Alto: ${oks} conferências ok, ${falhas} falharam`);
process.exit(falhas ? 1 : 0);
