// Turtle.geo: o Mar Alto, o nível avançado. Treze ilhas à noite, em cinco águas; cada uma abre quando a pessoa termina o mundo
// de que ela depende, em qualquer ordem. O progresso fica em estado().avancado: não entra na ordem das lições, nos carimbos,
// no percentual nem no certificado.
import { t, tx, L, getLang } from './i18n.js';
import { h, s, limpar, rico, icone, bicho, cena } from './ui.js';
import * as E from './estado.js';
import { cursoCompleto } from './certificado.js';

const BASE = new URL('../../conteudo/avancado/', import.meta.url);
const pega = async u => { const r = await fetch(new URL(u, BASE)); if (!r.ok) throw new Error(u); return r.json(); };
export const carregarIndice = () => pega('indice.json');
const guardadas = new Map();
export async function carregarMissao(id) {
  if (!guardadas.has(id)) guardadas.set(id, await pega(`${id}.json`));
  return guardadas.get(id);
}

const mundoDe = (C, m) => C.mundos.find(x => x.numero === m.mundo);
const idsDe = m => [...m.licoes, m.desafio];
const jaMexeu = id => { const r = E.estado().avancado[id]; return !!(r && (r.concluida || r.passo > 0)); };
// Abre com o mundo ligado (ou com o curso inteiro). Uma missão começada nunca volta a fechar.
export const aberta = (C, m) => jaMexeu(m.id) || cursoCompleto(C) || idsDe(mundoDe(C, m)).every(E.concluida);
export function contagem(C) {
  const ms = C.avancado.missoes;
  return { total: ms.length, feitas: ms.filter(m => E.concluida(m.id)).length, abertas: ms.filter(m => aberta(C, m)).length };
}
const proxima = C => C.avancado.missoes.find(m => aberta(C, m) && !E.concluida(m.id)) || null;
const falta = (C, m) => {
  const w = mundoDe(C, m), ids = idsDe(w), n = ids.filter(E.concluida).length;
  return { n, total: ids.length, titulo: tx(w.titulo), numero: w.numero };
};
const situacao = c => c.feitas === c.total ? L(`As ${c.total} ilhas visitadas`, `All ${c.total} islands visited`)
  : c.feitas ? L(`${c.feitas} de ${c.total} ilhas visitadas · ${c.abertas} abertas`, `${c.feitas} of ${c.total} islands visited · ${c.abertas} open`)
    : c.abertas ? L(`${c.abertas} de ${c.total} ilhas abertas`, `${c.abertas} of ${c.total} islands open`) : L(`${c.total} ilhas. A primeira abre no Mundo 03.`, `${c.total} islands. The first opens with World 03.`);

// ---------- entradas na folha do atlas ----------
export function garrafa(C) {
  if (!C.avancado.missoes.length) return null;
  const c = contagem(C);
  return h('a', { class: 'garrafa', href: '#/mar-alto' }, h('img', { src: 'img/mar-alto/garrafa.svg', alt: '', width: 330, height: 140 }),
    h('span', { class: 'garrafa-txt' }, h('b', {}, L('Mensagem do Mar Alto', 'Message from the High Seas')), h('span', {}, L('Nível avançado. ', 'Advanced level. '), situacao(c))));
}

export function noite(C) {
  if (!C.avancado.missoes.length) return null;
  const c = contagem(C);
  return h('section', { class: 'noite', 'aria-labelledby': 'noite-t' },
    h('div', { class: 'noite-ceu', 'aria-hidden': 'true' }, h('img', { class: 'so-d', src: 'img/mar-alto/ceu-d.svg', alt: '' }), h('img', { class: 'so-m', src: 'img/mar-alto/ceu-m.svg', alt: '' })),
    h('img', { class: 'noite-baleia', src: 'img/mar-alto/baleia.svg', alt: '', 'aria-hidden': 'true', width: 380, height: 360, loading: 'lazy' }),
    h('div', { class: 'noite-txt' },
      h('p', { class: 'noite-selo' }, L('Nível avançado', 'Advanced level')),
      h('h2', { id: 'noite-t' }, L('O Mar Alto', 'The High Seas')),
      h('p', {}, L('Depois do atlas, o mar fica fundo: treze ilhas, cada uma com um caso para resolver escrevendo código.', 'Past the atlas, the sea gets deep: thirteen islands, each with a case to solve by writing code.')),
      h('p', { class: 'noite-sit' }, situacao(c)),
      h('a', { class: 'btn alt', href: '#/mar-alto' }, L('Olhar o Mar Alto', 'Look at the High Seas'))));
}

// ---------- o lugar ----------
function ilha(C, m, atual) {
  const ok = E.concluida(m.id), livre = aberta(C, m), meio = !ok && (E.estado().avancado[m.id]?.passo || 0) > 0;
  const f = falta(C, m);
  const estado = ok ? L('Visitada', 'Visited') : meio ? L('Continue de onde parou', 'Pick up where you left off') : livre ? L(`Aberta · ${m.minutos} min`, `Open · ${m.minutos} min`)
    : L(`Abre com o Mundo ${f.numero} (${f.n} de ${f.total})`, `Opens with World ${f.numero} (${f.n} of ${f.total})`);
  const corpo = [h('span', { class: 'ilha-cena' }, cena(m.id), ok ? h('span', { class: 'ilha-pino', 'aria-hidden': 'true' }, icone('certo')) : null,
    atual ? bicho('turtle', 'ilha-turtle') : null),
  h('span', { class: 'marco-tira' }, h('b', {}, tx(m.titulo)), h('span', { class: 'marco-estado' }, livre ? null : icone('cadeado'), estado))];
  return h('li', { class: `ilha ${ok ? 'feita' : ''} ${livre ? 'livre' : 'trancada'} ${atual ? 'atual' : ''}` },
    livre ? h('a', { href: `#/mar-alto/${m.id}`, 'aria-describedby': `r-${m.id}`, 'aria-current': atual ? 'step' : null }, ...corpo) : h('div', { class: 'ilha-corpo' }, ...corpo),
    h('p', { class: 'ilha-resumo', id: `r-${m.id}` }, tx(m.resumo)));
}

export function telaMarAlto(C, raiz, rodape) {
  const av = C.avancado, c = contagem(C), prox = proxima(C);
  const por = Object.fromEntries(av.missoes.map(m => [m.id, m]));
  const rota = s('svg', { class: 'ma-rota', 'aria-hidden': 'true' }, s('path'));
  const mar = h('div', { class: 'ma-mar' }, rota,
    av.aguas.map((a, k) => h('section', { class: `agua-trecho t${k + 1} ${k % 2 ? 'volta' : 'vai'} n${a.missoes.length}`, 'aria-labelledby': `ag-${k}` },
      h('h2', { class: 'ma-placa', id: `ag-${k}` }, tx(a.nome)),
      h('ol', { class: 'ilhas' }, a.missoes.map(id => ilha(C, por[id], prox?.id === id))),
      k === 1 ? h('img', { class: 'ma-baleia', src: 'img/mar-alto/baleia.svg', alt: '', width: 380, height: 360, loading: 'lazy' }) : null,
      k === 3 ? h('img', { class: 'ma-cardume', src: 'img/mar-alto/cardume.svg', alt: '', width: 300, height: 124, loading: 'lazy' }) : null)));
  limpar(raiz).append(h('article', { class: 'mar-alto' },
    h('header', { class: 'ma-ceu' },
      h('div', { class: 'noite-ceu', 'aria-hidden': 'true' }, h('img', { class: 'so-d', src: 'img/mar-alto/ceu-d.svg', alt: '' }), h('img', { class: 'so-m', src: 'img/mar-alto/ceu-m.svg', alt: '' })),
      h('div', { class: 'ma-abre' },
        h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
        h('p', { class: 'noite-selo' }, L('Nível avançado', 'Advanced level')),
        h('h1', { tabindex: '-1' }, L('O Mar Alto', 'The High Seas')),
        h('p', { class: 'ma-lead' }, L('Aqui a rota não tem ordem. Cada ilha é um caso inteiro, e você escreve o código que o resolve.', 'Here the route has no order. Each island is a whole case, and you write the code that solves it.')),
        h('p', { class: 'noite-sit' }, situacao(c)))),
    h('p', { class: 'ma-regra' }, L('Uma ilha abre quando você termina o mundo de que ela depende. Dá XP na primeira visita. O certificado e os carimbos continuam só com as 50 lições.', 'An island opens when you finish the world it depends on. It gives XP on the first visit. The certificate and the stamps still rest on the 50 lessons alone.')),
    mar), rodape);
  rodape.classList.add('rodape-noite');
  return tracar(mar, rota);
}

// A rota pontilhada passa por trás das ilhas. As posições vêm do CSS, então ela é medida na tela e refeita quando a tela muda.
function tracar(mar, svg) {
  const linha = svg.firstChild;
  const desenhar = () => {
    const base = mar.getBoundingClientRect();
    if (!base.width) return;
    const ps = [...mar.querySelectorAll('.ilha-cena, .cm-carta .cena')].map(e => { const r = e.getBoundingClientRect(); return [r.left - base.left + r.width / 2, r.top - base.top + r.height * .62]; });
    svg.setAttribute('viewBox', `0 0 ${base.width} ${base.height}`);
    let d = `M${ps[0][0].toFixed(0)} ${ps[0][1].toFixed(0)}`;
    for (let i = 0; i < ps.length - 1; i++) {
      const p0 = ps[Math.max(0, i - 1)], p1 = ps[i], p2 = ps[i + 1], p3 = ps[Math.min(ps.length - 1, i + 2)], k = 5;
      d += `C${[p1[0] + (p2[0] - p0[0]) / k, p1[1] + (p2[1] - p0[1]) / k, p2[0] - (p3[0] - p1[0]) / k, p2[1] - (p3[1] - p1[1]) / k, p2[0], p2[1]].map(v => v.toFixed(0)).join(' ')}`;
    }
    linha.setAttribute('d', d);
  };
  desenhar();
  const ro = new ResizeObserver(desenhar);
  ro.observe(mar);
  return () => ro.disconnect();
}

// ---------- coleção e caderno ----------
export function secaoColecao(C) {
  if (!C.avancado.missoes.length) return null;
  const c = contagem(C), tudo = c.feitas === c.total;
  // uma carta náutica: as ilhas no lugar, ligadas pela rota; a cor entra em cada uma quando a pessoa a visita
  const rota = s('svg', { class: 'ma-rota', 'aria-hidden': 'true' }, s('path'));
  const carta = h('div', { class: 'cm-carta' }, rota, h('img', { class: 'cm-rosa', src: 'img/ui/rosa.svg', alt: '', width: 120, height: 120 }),
    h('ol', { class: 'cm-ilhas' }, C.avancado.missoes.map(m => { const ok = E.concluida(m.id); return h('li', { class: ok ? 'ok' : '' }, cena(m.id), h('span', { class: 'cm-nome' }, tx(m.titulo), h('span', { class: 'visualmente-oculto' }, ok ? L(', visitada', ', visited') : L(', por visitar', ', not visited yet')))); })));
  tracar(carta, rota);
  return h('section', { class: 'colecao-mar', 'aria-labelledby': 'cm-t' },
    h('span', { class: `carimbo ${tudo ? 'ganho' : ''}`, 'aria-hidden': 'true' }, icone('estrela')),
    h('div', {}, h('p', { class: 'noite-selo' }, L('Nível avançado', 'Advanced level')), h('h2', { id: 'cm-t' }, L('O Mar Alto', 'The High Seas')),
      h('p', {}, situacao(c), '. ', L('Esta conta é separada: não muda os carimbos nem o certificado.', 'This count is separate: it does not change the stamps or the certificate.')),
      h('a', { class: 'btn alt mini', href: '#/mar-alto' }, L('Ir para o Mar Alto', 'Go to the High Seas'))), carta);
}

export function secaoCaderno(C) {
  const feitas = C.avancado.missoes.filter(m => E.concluida(m.id));
  if (!feitas.length) return null;
  const corpo = h('div', {}, h('p', { class: 'vazio-txt' }, L('Abrindo as anotações…', 'Opening the notes…')));
  Promise.all(feitas.map(m => carregarMissao(m.id))).then(ds => {
    const termos = ds.flatMap(d => (d.cartoes || []).filter(x => x.termo).map(x => x.termo));
    limpar(corpo).append(h('dl', { class: 'termos' }, termos.flatMap(x => [h('dt', {}, tx(x.termo)), h('dd', {}, tx(x.def))])),
      h('ul', { class: 'regras' }, ds.map(d => rico(d.diario, 'li'))));
  }).catch(() => limpar(corpo).append(h('p', {}, t('erroCarregar'))));
  return h('section', { class: 'caderno-mundo caderno-mar' }, cena(feitas.at(-1).id), h('h2', {}, L('Nível avançado · O Mar Alto', 'Advanced level · The High Seas')), corpo);
}

// ---------- rascunhos: o código da pessoa fica só neste aparelho, separado do progresso ----------
const CH = 'turtle-geo:rascunhos';
const ler = () => { try { return JSON.parse(localStorage.getItem(CH)) || {}; } catch { return {}; } };
const grava = o => { try { localStorage.setItem(CH, JSON.stringify(o)); } catch { /* sem armazenamento: o rascunho não é guardado */ } };
const chave = (tipo, id) => `${tipo}:${getLang()}:${id}`;
export const rascunhos = {
  ler: id => ler()[chave('r', id)] ?? null,
  guardar: (id, codigo) => { const o = ler(); if (codigo == null) delete o[chave('r', id)]; else o[chave('r', id)] = codigo.slice(0, 20000); grava(o); },
  aceito: id => ler()[chave('ok', id)] ?? null,
  aceitar: (id, codigo) => { const o = ler(); o[chave('ok', id)] = codigo.slice(0, 20000); o[chave('r', id)] = o[chave('ok', id)]; grava(o); },
  apagar: () => { try { localStorage.removeItem(CH); } catch { /* sem armazenamento */ } },
};
