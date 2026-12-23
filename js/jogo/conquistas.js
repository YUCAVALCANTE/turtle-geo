// Turtle.geo: conquistas, os carimbos da coleção. Celebram o que o próprio jogo consegue observar (concluir um mundo,
// prever bem, acertar sem errar, revisar). Não liberam nada: XP e carimbos não substituem domínio.
import { L } from './i18n.js';
import { h, icone } from './ui.js';

const doMundo = (no, icone, pt, en, dpt, den) => ({
  id: `mundo-${no}`, icone, nome: { pt, en }, desc: { pt: `Mundo ${no}: ${dpt}.`, en: `World ${no}: ${den}.` },
  medir: (C, st) => {
    const m = C.mundos.find(x => x.numero === no);
    const ids = m ? [...m.licoes, m.desafio] : [];
    return { feitos: ids.filter(id => st.licoes[id]?.concluida).length, total: ids.length };
  },
});

export const CONQUISTAS = [
  doMundo('01', 'rosa', 'Norte na mão', 'North in hand', 'coordenadas na ordem certa', 'coordinates in the right order'),
  doMundo('02', 'regua', 'Régua curva', 'Curved ruler', 'distância de verdade, em quilômetros', 'real distance, in kilometres'),
  doMundo('03', 'camadas', 'Contorno firme', 'Firm outline', 'pontos, linhas e polígonos válidos', 'valid points, lines and polygons'),
  doMundo('04', 'bandeira', 'Terra passada a limpo', 'Earth laid flat', 'projeções escolhidas com motivo', 'projections chosen for a reason'),
  doMundo('05', 'livro', 'Banca arrumada', 'Tidy stall', 'camadas lidas, filtradas e conferidas', 'layers read, filtered and checked'),
  doMundo('06', 'pino', 'Quem está perto', 'Who is near', 'junções, buffers e contagem sem repetição', 'joins, buffers and counts with no repeats'),
  doMundo('07', 'ajustes', 'Cor que não engana', 'Honest colour', 'mapas temáticos com taxa, classes e legenda', 'thematic maps with rates, classes and a legend'),
  doMundo('08', 'seta', 'Prático de rio', 'River pilot', 'redes, caminhos e o critério certo', 'networks, paths and the right criterion'),
  doMundo('09', 'lupa', 'Olho lá de cima', 'Eye in the sky', 'pixels, índices e o que a imagem não mostra', 'pixels, indices and what the image does not show'),
  doMundo('10', 'estrela', 'Atlas assinado', 'Signed atlas', 'um projeto inteiro, do dado à ressalva', 'a whole project, from data to caveats'),
  {
    id: 'previsor', icone: 'lampada', nome: { pt: 'Faro de rota', en: 'Nose for the route' },
    desc: { pt: 'Acertou 6 previsões antes de testar.', en: 'Got 6 predictions right before testing.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.certa).length, 6), total: 6 }),
  },
  {
    id: 'surpresa', icone: 'volta', nome: { pt: 'Mudança de rumo', en: 'Change of course' },
    desc: { pt: 'Teve certeza, viu que não era e seguiu viagem. Duas vezes.', en: 'Was sure, saw it was not so and sailed on. Twice.' },
    medir: (C, st) => ({ feitos: Math.min((st.previsoes || []).filter(p => p.conf === 3 && !p.certa).length, 2), total: 2 }),
  },
  {
    id: 'limpo', icone: 'certo', nome: { pt: 'Impressão sem borrão', en: 'Print without a smudge' },
    desc: { pt: 'Concluiu 5 lições sem errar nenhuma resposta.', en: 'Completed 5 lessons without a single wrong answer.' },
    medir: (C, st) => ({ feitos: Math.min(Object.values(st.licoes).filter(r => r.concluida && r.semErro).length, 5), total: 5 }),
  },
  {
    id: 'memoria', icone: 'chama', nome: { pt: 'Memória de tartaruga', en: 'Turtle memory' },
    desc: { pt: 'Fez a revisão em 3 dias diferentes. Tartarugas voltam à praia onde nasceram.', en: 'Did the review on 3 different days. Turtles return to the beach where they were born.' },
    medir: (C, st) => ({ feitos: Math.min((st.revisoes || []).length, 3), total: 3 }),
  },
];

export function calcularConquistas(C, st) {
  return CONQUISTAS.map(c => {
    const { feitos, total } = c.medir(C, st);
    return { ...c, feitos, total, ganha: total > 0 && feitos >= total };
  });
}
export const idsGanhas = (C, st) => new Set(calcularConquistas(C, st).filter(c => c.ganha).map(c => c.id));
export const novasDesde = (C, st, antes) => calcularConquistas(C, st).filter(c => c.ganha && !antes.has(c.id));

// O carimbo: um bloco de madeira entintado com o ícone vazado; por ganhar, só o contorno
export const seloSVG = (c, ganha = true) => h('span', { class: `carimbo ${ganha ? 'ganho' : ''}`, 'aria-hidden': 'true' }, icone(c.icone));

const rotuloProgresso = c => c.ganha ? L('Conquistada', 'Earned') : L(`${c.feitos} de ${c.total}`, `${c.feitos} of ${c.total}`);

// Seção do mapa com todas as conquistas e quanto falta para cada uma
export function secaoConquistas(C, st) {
  const lista = calcularConquistas(C, st);
  const n = lista.filter(c => c.ganha).length;
  return h('section', { class: 'conquistas', 'aria-labelledby': 'conq-t' },
    h('div', { class: 'conq-cab' }, h('h2', { id: 'conq-t' }, L('Carimbos', 'Stamps')),
      h('p', { class: 'small' }, L(`${n} de ${lista.length}. Marcam o caminho; não liberam nada.`, `${n} of ${lista.length}. They mark the path; they don't unlock anything.`))),
    h('ul', { class: 'conq-lista' }, lista.map(c => h('li', { class: `conq ${c.ganha ? 'ganha' : ''}` },
      seloSVG(c, c.ganha),
      h('div', {}, h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en)),
        h('p', { class: 'conq-prog' }, rotuloProgresso(c),
          c.ganha ? null : h('progress', { class: 'conq-barra', max: c.total, value: c.feitos, 'aria-hidden': 'true' })))))));
}

// Cartão que aparece quando uma conquista nova chega (fim de missão ou de revisão)
export function avisoNovas(novas) {
  if (!novas.length) return null;
  return h('div', { class: 'conq-nova', role: 'status' },
    ...novas.map(c => h('div', { class: 'conq-nova-item' }, seloSVG(c, true),
      h('div', {}, h('p', { class: 'kicker' }, L('Novo carimbo', 'New stamp')), h('b', {}, L(c.nome.pt, c.nome.en)), h('p', {}, L(c.desc.pt, c.desc.en))))));
}
