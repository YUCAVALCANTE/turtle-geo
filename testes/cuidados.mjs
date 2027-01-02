// Cuidados que o teste de quem só acerta não pega: duplo clique, progresso que não está sendo guardado, missão ainda fechada e laço infinito no Python.
// Uso: node testes/cuidados.mjs http://localhost:8765/   (servidor na raiz do repositório)
import { createRequire } from 'module';
const { chromium } = createRequire(import.meta.url)('playwright');
const BASE = (process.argv[2] || 'http://localhost:8765/').replace(/\/?$/, '/');
let falhas = 0, oks = 0, n = 0;
const ok = (c, m) => { if (c) oks++; else { falhas++; console.log('  FALHOU:', m); } };
const b = await chromium.launch();
async function pagina(h = '', antes) {
  const ctx = await b.newContext({ viewport: { width: 1280, height: 900 }, locale: 'pt-BR', reducedMotion: 'reduce', serviceWorkers: 'block' });
  const p = await ctx.newPage(); p.setDefaultTimeout(10000); p.on('pageerror', e => ok(false, `erro na página: ${e.message}`));
  if (antes) await p.addInitScript(antes);
  await p.goto(`${BASE}?n=${n++}${h}`); await p.waitForFunction(() => document.body.innerText.length > 80 && performance.getEntriesByType('resource').some(e => e.name.includes('js/jogo/cuidados.js') && e.responseEnd)); await p.waitForLoadState('networkidle').catch(() => {}); await p.waitForTimeout(400);
  return p;
}
const meio = async (p, s) => { const q = await p.locator(s).first().boundingBox(); return [q.x + q.width / 2, q.y + q.height / 2]; };
// há na tela, à vista, um texto que casa com o padrão?
const ve = (p, re) => p.waitForFunction(s => [...document.querySelectorAll('[role=region] p, [role=alert], [role=status], p')].some(e => { const q = e.getBoundingClientRect(); return q.width > 60 && q.height > 10 && new RegExp(s).test(e.textContent); }), re.source, { timeout: 4000 }).then(() => true, () => false);
const casos = {
  // o botão que nasce no lugar do outro não recebe o segundo clique; no mesmo botão, dois cliques continuam valendo dois
  async duploClique() {
    const p = await pagina();
    await p.evaluate(() => {
      window.passos = []; window.somas = 0;
      const a = document.createElement('button'), m = document.createElement('button');
      a.id = 'cd-a'; a.textContent = 'Verificar'; m.id = 'cd-m'; m.textContent = '+';
      a.onclick = () => { passos.push(a.textContent); const s = document.createElement('button'); s.id = 'cd-s'; s.textContent = 'Seguir'; s.style.cssText = a.style.cssText; s.onclick = () => passos.push('Seguir'); a.replaceWith(s); s.focus(); };
      m.onclick = () => { somas++; };
      a.style.cssText = 'position:fixed;left:40%;top:40%;width:200px;height:60px;z-index:99999'; m.style.cssText = 'position:fixed;left:40%;top:60%;width:200px;height:60px;z-index:99999';
      document.body.append(a, m);
    });
    const passos = () => p.evaluate(() => passos.join('>'));
    await p.mouse.dblclick(...await meio(p, '#cd-a'));
    ok(await passos() === 'Verificar', `duplo clique em Verificar não aciona o Seguir (${await passos()})`);
    await p.waitForTimeout(600); await p.locator('#cd-s').focus();
    for (let i = 0; i < 4; i++) await p.keyboard.down('Enter');
    await p.keyboard.up('Enter');
    ok(await passos() === 'Verificar>Seguir', `Enter segurado vale uma vez só (${await passos()})`);
    await p.mouse.dblclick(...await meio(p, '#cd-m'));
    ok(await p.evaluate(() => somas) === 2, 'dois cliques rápidos no mesmo botão continuam valendo dois');
  },
  async semGuardar() {
    const p = await pagina();
    await p.evaluate(async () => { const E = await import('./js/jogo/estado.js'); Storage.prototype.setItem = () => { throw new DOMException('cheio', 'QuotaExceededError'); }; E.ajustar('provaDeEspaco', 1); });
    ok(await ve(p, /não (está|deixa) guard/), 'navegador cheio no meio do jogo: o aviso aparece na hora');
  },
  async aindaFechada() {
    for (const h of ["#/licao/m10-missao"]) { const p = await pagina(h); ok(await ve(p, /abre quando|ainda está (fechada|bloqueada)|conclua a anterior|[Cc]onclu/), `${h} fechado: a pessoa volta ao mapa sabendo por quê`); }
  },
  // o Python de mentira trava em "laco" como o de verdade trava em "while True" (e o tempo máximo corre depressa)
  async laco() {
    const p = await pagina('', () => {
      const st = window.setTimeout; window.setTimeout = (f, t, ...a) => st(f, t >= 8000 ? 400 : t, ...a);
      window.Worker = class {
        fila = []; preso = false;
        postMessage(m) { this.fila.push(m); st(() => this.anda(), 10); }
        anda() {
          if (this.preso || this.morto) return;
          const m = this.fila.shift(); if (!m) return;
          if (m.tipo === 'rodar') this.onmessage({ data: { id: m.id, fase: 'rodando' } });
          if (m.pedido?.codigo === 'laco') { this.preso = true; return; }
          this.onmessage({ data: { id: m.id, r: { ok: true, codigo: m.pedido?.codigo } } });
        }
        terminate() { this.morto = true; }
      };
    });
    const r = await p.evaluate(async () => {
      const P = await import('./js/jogo/python.js'), ate = (x, n) => Promise.race([x, new Promise(f => setTimeout(() => f(n), 1500))]);
      const preso = P.rodar({ codigo: 'laco' }), fila = P.rodar({ codigo: 'bom' });
      const tempo = (await ate(preso, {})).erro?.tipo, atras = (await ate(fila, {})).ok;
      const outro = P.rodar({ codigo: 'laco' }); await new Promise(f => setTimeout(f, 100));
      location.hash = '#/certificado'; await new Promise(f => setTimeout(f, 50));
      return { tempo, atras, saiu: (await ate(outro, {})).erro?.tipo, depois: (await ate(P.rodar({ codigo: 'bom' }), {})).ok };
    });
    ok(r.tempo === 'Tempo' && r.atras === true, `o laço é parado e quem estava na fila roda (${JSON.stringify(r)})`);
    ok(r.saiu === 'Parado' && r.depois === true, `sair da missão solta o Python para o próximo exercício (${JSON.stringify(r)})`);
  },
};
const so = process.argv[3];
await Promise.all(Object.entries(casos).filter(([nome]) => !so || nome === so).map(([nome, f]) => f().catch(e => ok(false, `${nome}: ${e.message.slice(0, 300)}`))));
await b.close();
console.log(`cuidados: ${oks} verificações certas, ${falhas} falhas`);
process.exit(falhas ? 1 : 0);
