// Turtle.geo: o editor de Python. Um <textarea> comum (teclado, leitor de tela e celular funcionam como em qualquer campo),
// com as cores por baixo, números de linha e peças que preenchem a próxima lacuna ___.
import { L } from './i18n.js';
import { h, limpar } from './ui.js';
import { som } from './audio.js';

const PALAVRAS = new Set('and as assert break class continue def del elif else except False finally for from if import in is lambda None not or pass raise return True try while with yield'.split(' '));
const RE = /(#.*)|("""[\s\S]*?"""|f?"(?:[^"\\\n]|\\.)*"|f?'(?:[^'\\\n]|\\.)*')|(___)|(\b\d+(?:\.\d+)?\b)|([A-Za-zÀ-ÿ_]\w*)(?=(\s*\()?)/g;
export function colorir(cod) {
  const fr = document.createDocumentFragment(); let u = 0;
  for (const m of cod.matchAll(RE)) {
    if (m.index > u) fr.append(cod.slice(u, m.index));
    const c = m[1] ? 'com' : m[2] ? 'txt' : m[3] ? 'lac' : m[4] ? 'num' : PALAVRAS.has(m[5]) ? 'pal' : m[6] ? 'fun' : '';
    fr.append(c ? h('span', { class: `py-${c}` }, m[0]) : m[0]); u = m.index + m[0].length;
  }
  fr.append(cod.slice(u)); return fr;
}
// Trecho de código só para ler
export const trecho = cod => h('pre', { class: 'trecho', tabindex: '0', role: 'region', 'aria-label': L('Trecho de código Python', 'Python code snippet') }, h('code', {}, colorir(cod)));

export function criarEditor({ codigo, pecas = [], rotulo, aoMudar }) {
  const area = h('textarea', { class: 'ed-area', spellcheck: 'false', autocapitalize: 'off', autocomplete: 'off', autocorrect: 'off', wrap: 'off', 'aria-label': rotulo || L('Código Python', 'Python code') });
  const cores = h('pre', { class: 'ed-cores', 'aria-hidden': 'true' }), linhas = h('div', { class: 'ed-linhas', 'aria-hidden': 'true' });
  let el;
  // no celular a linha comprida quebra em vez de rolar para o lado: a régua invisível diz quantas linhas de tela cada linha do código ocupa,
  // e o número fica só na primeira delas
  const regua = h('div', { class: 'ed-cores ed-regua', 'aria-hidden': 'true' }), estreito = matchMedia('(max-width: 900px)');
  const numerar = () => {
    const ls = area.value.split('\n');
    let voltas = ls.map(() => 1);
    if (estreito.matches && area.clientWidth) {
      limpar(regua).append(...ls.map(l => h('div', {}, l || '\u200b')));
      const alto = parseFloat(getComputedStyle(regua).lineHeight);
      voltas = [...regua.children].map(d => Math.max(1, Math.round(d.getBoundingClientRect().height / alto)));
      limpar(regua);
    }
    linhas.textContent = voltas.map((v, i) => i + 1 + '\n'.repeat(v - 1)).join('\n');
    area.rows = Math.max(4, voltas.reduce((a, b) => a + b, 0));
  };
  const pintar = () => { limpar(cores).append(colorir(area.value + '\n')); numerar(); if (el) sobra(); aoMudar?.(area.value); };
  area.value = codigo;
  area.addEventListener('input', pintar);
  // linha comprida: a beirada direita avisa que o código continua
  const sobra = () => el.classList.toggle('tem-mais', area.scrollLeft + area.clientWidth < area.scrollWidth - 4);
  area.addEventListener('scroll', () => { cores.scrollLeft = area.scrollLeft; el.classList.toggle('tem-antes', area.scrollLeft > 4); sobra(); });
  let largura = 0;
  new ResizeObserver(() => { if (area.clientWidth !== largura) { largura = area.clientWidth; numerar(); } sobra(); }).observe(area);
  const inserir = txt => {
    const i = area.value.indexOf('___');
    const [a, b] = i >= 0 ? [i, i + 3] : [area.selectionStart, area.selectionEnd];
    area.setRangeText(txt, a, b, 'end'); som('clique'); pintar();
  };
  area.addEventListener('keydown', e => {
    if (e.key === 'Enter' && !e.ctrlKey && !e.metaKey && !e.shiftKey) { // mantém o recuo da linha de cima
      const l = area.value.slice(0, area.selectionStart).split('\n').pop(), r = (l.match(/^ */) || [''])[0] + (/:\s*$/.test(l) ? '    ' : '');
      if (r) { e.preventDefault(); area.setRangeText('\n' + r, area.selectionStart, area.selectionEnd, 'end'); pintar(); }
    }
  });
  const barra = h('div', { class: 'ed-simbolos', role: 'group', 'aria-label': L('Símbolos e recuo', 'Symbols and indent') },
    [['    ', L('recuo', 'indent')], ['()', '( )'], ['[]', '[ ]'], ['""', '" "'], ['_', '_'], ['=', '='], ['.', '.'], [',', ',']].map(([v, r]) => h('button', { type: 'button', class: 'simb', onclick: () => {
      area.setRangeText(v, area.selectionStart, area.selectionEnd, 'end'); if (/^(\(\)|\[\]|"")$/.test(v)) area.selectionStart = area.selectionEnd = area.selectionEnd - 1; pintar(); area.focus(); } }, r)));
  const chips = pecas.length ? h('div', { class: 'ed-pecas', role: 'group', 'aria-label': L('Peças que preenchem a próxima lacuna', 'Pieces that fill the next blank') }, h('span', { class: 'ed-pecas-rot' }, L('Peças', 'Pieces')), pecas.map(p => h('button', { type: 'button', class: 'peca', onclick: () => inserir(p) }, h('code', {}, p)))) : null;
  el = h('div', { class: 'editor' }, h('div', { class: 'ed-folha' }, linhas, h('div', { class: 'ed-pilha' }, cores, regua, area)), chips, barra);
  pintar();
  return { el, area, get valor() { return area.value; }, set valor(v) { area.value = v; pintar(); } };
}
