// Turtle.geo: peças de tela.
import { t, tx, L } from './i18n.js';

export function h(tag, attrs = {}, ...filhos) {
  const el = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else if (k === 'class') el.className = v;
    // estilo pelo CSSOM (a política de segurança da página não aceita o atributo style)
    else if (k === 'style') String(v).split(';').forEach(d => { const i = d.indexOf(':'); if (i > 0) el.style.setProperty(d.slice(0, i).trim(), d.slice(i + 1).trim()); });
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

// Elementos SVG (h() cria HTML)
const NS = 'http://www.w3.org/2000/svg';
export function s(tag, attrs = {}, ...filhos) {
  const el = document.createElementNS(NS, tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k.startsWith('on') && typeof v === 'function') el.addEventListener(k.slice(2), v);
    else el.setAttribute(k, v === true ? '' : v);
  }
  for (const f of filhos.flat(Infinity)) if (f != null && f !== false) el.append(f instanceof Node ? f : document.createTextNode(String(f)));
  return el;
}

let vivo;
export function anunciar(msg) {
  vivo = vivo || document.getElementById('anuncio');
  if (!vivo) return;
  vivo.textContent = '';
  setTimeout(() => { vivo.textContent = msg; }, 50);
}

// Ação sem volta: o primeiro clique só pergunta e quem confirma é outro clique, separado.
// Duplo clique, toque duplo e tecla segurada contam como um clique só.
export function cliqueSeparado() {
  let ultimo = -1e9;
  return e => { const colado = e.detail > 1 || e.timeStamp - ultimo < 600; ultimo = e.timeStamp; return !colado; };
}

// Esvazia o elemento e devolve um append que ignora null/false (o append nativo escreveria "null")
export const limpar = el => {
  el.replaceChildren();
  return { append: (...k) => { el.append(...k.flat(Infinity).filter(x => x != null && x !== false)); return el; } };
};

export function svgUso(simbolo, viewBox, classe) {
  return s('svg', { viewBox, 'aria-hidden': 'true', class: classe }, s('use', { href: `#${simbolo}` }));
}

// Ícones entalhados (símbolos na página, de img/ui/icones.svg)
export const icone = (nome, classe = '') => svgUso(`i-${nome}`, '0 0 64 64', `ic ${classe}`);

// Os bichos: Turtle (tartaruga-verde, guia), Siri (maria-farinha, aprendiz) e Dona Iara (peixe-boi-marinho, mentora).
// Cada um é um <template> na página; clonar deixa as partes (nadadeiras, garras, pálpebra) livres para se mexer.
const QUEM = { turtle: ['Turtle', 'Turtle'], siri: ['Siri', 'Siri'], iara: ['Dona Iara', 'Dona Iara'] };
export const nomeQuem = q => L(...(QUEM[q] || QUEM.turtle));
export function bicho(quem, classe = '') {
  const el = (document.getElementById(`tpl-${quem}`) || document.getElementById('tpl-turtle')).content.firstElementChild.cloneNode(true);
  el.setAttribute('class', `vivo vivo-${quem} ${classe}`); el.setAttribute('aria-hidden', 'true');
  return el;
}
// Uma cena impressa em duas chapas: a cor embaixo e a matriz preta em cima, com um pequeno desencontro de registro
export function cena(nome, classe = '') {
  return h('div', { class: `cena ${classe}`, 'aria-hidden': 'true' },
    // as ilhas do Mar Alto têm uma chapa a mais: o recorte de papel que as solta do mar escuro
    /^a\d\d$/.test(nome) ? h('img', { class: 'chapa-papel', src: `img/cenas/${nome}-papel.svg`, alt: '', width: 560, height: 420, decoding: 'async' }) : null,
    h('img', { class: 'chapa-cor', src: `img/cenas/${nome}-cor.svg`, alt: '', width: 560, height: 420, decoding: 'async' }),
    h('img', { class: 'chapa-preta', src: `img/cenas/${nome}-matriz.svg`, alt: '', width: 560, height: 420, decoding: 'async' }));
}
// Reação momentânea do bicho: feliz (pula e acena), pensa (inclina), erro (encolhe), festa (nada em roda)
export function reagir(el, tipo) {
  if (!el) return;
  ['feliz', 'pensa', 'erro', 'festa'].forEach(c => el.classList.remove('r-' + c));
  void el.getBoundingClientRect();
  el.classList.add('r-' + tipo);
  clearTimeout(el._r); el._r = setTimeout(() => el.classList.remove('r-' + tipo), 1400);
}
// Pose que fica: no acerto a nadadeira sobe, no erro a cabeça baixa e o olho semicerra
export function posar(el, tipo) {
  el.classList.remove('p-feliz', 'p-erro', 'p-festa');
  if (tipo) el.classList.add('p-' + tipo);
}

export function fala(quem, ...conteudo) {
  return h('div', { class: `fala fala-${quem}` }, h('div', { class: 'fala-poca' }, bicho(quem, 'fala-bicho')), h('div', { class: 'fala-tira' }, h('p', { class: 'fala-quem' }, nomeQuem(quem)), ...conteudo));
}

// Texto do conteúdo com **destaque** e `código` (nada de HTML vindo do JSON)
export function rico(o, tag = 'p', attrs = {}) {
  const el = h(tag, attrs);
  String(tx(o)).split(/(\*\*[^*]+\*\*|`[^`]+`)/).forEach(p => {
    if (/^\*\*[^*]+\*\*$/.test(p)) el.append(h('strong', {}, p.slice(2, -2)));
    else if (/^`[^`]+`$/.test(p)) el.append(h('code', {}, p.slice(1, -1)));
    else if (p) el.append(p);
  });
  return el;
}

export function retorno(tipo, titulo, ...texto) {
  return h('div', { class: `retorno retorno-${tipo}`, role: tipo === 'nao' ? 'alert' : 'status' },
    h('p', { class: 'retorno-titulo' }, titulo), ...texto.filter(Boolean).map(x => typeof x === 'string' || (x && !(x instanceof Node)) ? rico(x) : x));
}

// Tabela simples de dados (fichas de campo). Valor null aparece como "sem registro".
export function tabelaDados({ colunas, linhas, legenda }) {
  return h('div', { class: 'tab-rolagem', tabindex: '0', role: 'region', 'aria-label': tx(legenda) || L('Tabela de dados', 'Data table') },
    h('table', { class: 'tab-dados' },
      legenda ? h('caption', {}, tx(legenda)) : null,
      h('thead', {}, h('tr', {}, colunas.map(c => h('th', { scope: 'col' }, tx(c))))),
      h('tbody', {}, linhas.map(l => h('tr', {}, l.map(v => v == null
        ? h('td', { class: 'nulo' }, h('span', { 'aria-hidden': 'true' }, '—'), h('span', { class: 'visualmente-oculto' }, L('sem registro', 'no record')))
        : h('td', { class: typeof v === 'number' ? 'num' : null }, typeof v === 'number' ? String(v).replace('.', L(',', '.')) : tx(v))))))));
}
export { L };
