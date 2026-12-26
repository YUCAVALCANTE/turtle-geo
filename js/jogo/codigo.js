// Turtle.geo: a missão de código. O editor fica na folha; o mapa, a saída e as verificações ficam ao lado (no celular, embaixo).
import { tx, L } from './i18n.js';
import { h, limpar, rico, icone, anunciar } from './ui.js';
import { criarEditor, trecho } from './editor.js';
import { mapaDados } from './mapa-dados.js';
import { rodar } from './python.js';
import { som } from './audio.js';
import { svgSolto } from './projeto.js';

// Os erros do Python em linguagem de gente. O texto original continua embaixo, porque também é para aprender a ler.
function traduzErro(e) {
  const m = e.msg || '', nome = (m.match(/'([^']+)'/) || [])[1];
  const T = {
    NameError: () => m.includes("'___'") ? L('Ainda tem lacuna `___` no código. Preencha todas antes de rodar.', 'There is still a `___` blank in the code. Fill them all before running.')
      : L(`O nome \`${nome}\` não existe até aqui. Confira a escrita, ou se ele foi criado numa linha mais acima.`, `The name \`${nome}\` does not exist yet. Check the spelling, or whether it was created on an earlier line.`),
    SyntaxError: () => L('O Python não entendeu a escrita dessa linha. Procure parêntese, aspas, vírgula ou dois-pontos faltando.', 'Python could not read this line. Look for a missing bracket, quote, comma or colon.'),
    IndentationError: () => L('O recuo dessa linha não combina com o bloco. Dentro de `for`, `if` e `def` use quatro espaços.', 'The indent of this line does not match its block. Inside `for`, `if` and `def` use four spaces.'),
    KeyError: () => L(`Não existe a chave ou coluna ${m}. Confira o nome exato nos dados.`, `There is no key or column ${m}. Check the exact name in the data.`),
    AttributeError: () => L('Esse objeto não tem o método ou atributo pedido. Confira a escrita.', 'This object does not have that method or attribute. Check the spelling.'),
    TypeError: () => L('Os tipos não combinam: talvez um texto no lugar de um número, ou um argumento a mais ou a menos.', 'The types do not match: perhaps text where a number should be, or one argument too many or too few.'),
    ModuleNotFoundError: () => L(`A biblioteca \`${nome}\` não está disponível nesta missão.`, `The library \`${nome}\` is not available in this mission.`),
    FileNotFoundError: () => L('Esse arquivo não existe aqui. Confira o nome na lista de dados da missão.', 'That file does not exist here. Check the name in the mission data list.'),
    GEOSException: () => L('Uma forma inválida entrou numa conta de união ou cruzamento, e o Shapely desistiu. Conserte cada forma antes de unir ou cruzar.', 'An invalid shape went into a union or overlay, and Shapely gave up. Repair each shape before joining or crossing it.'),
    ZeroDivisionError: () => L('Alguma conta dividiu por zero.', 'Something was divided by zero.'),
    Tempo: () => L('O código passou de 15 segundos e foi interrompido. Tem algum laço que não termina?', 'The code ran for over 15 seconds and was stopped. Is there a loop that never ends?'),
  };
  return (T[e.tipo] || (() => L('O Python parou com um erro.', 'Python stopped with an error.')))();
}

// saída em colunas (tabela do pandas) não quebra linha: as colunas precisam continuar uma embaixo da outra
const emTabela = t => t.split('\n').filter(l => /\S {2,}\S/.test(l)).length > 1;
export function exercicioCodigo(c) {
  const { ex, corpo, lado, botao, principal } = c;
  const sol = tx(ex.solucao);
  // no Mar Alto o código é longo: o rascunho fica guardado neste aparelho
  const av = c.av, rasc = av?.rascunhos, guardado = rasc?.ler(ex.id);
  const ed = criarEditor({ codigo: guardado ?? tx(ex.base), pecas: ex.pecas ? tx(ex.pecas) : [], aoMudar: v => { rasc?.guardar(ex.id, v === tx(ex.base) ? null : v); if (!c.feito()) principal.disabled = false; } });
  const saida = h('div', { class: 'saida', role: 'region', 'aria-label': L('Resultado do código', 'Code output'), tabindex: '0' }, h('p', { class: 'saida-vazia' }, L('Rode o código para ver a saída aqui.', 'Run the code to see its output here.')));
  const mapa = ex.semMapa ? null : mapaDados({ classe: 'mapa-missao', ...ex.painel, camadas: [] });
  const progresso = h('p', { class: 'py-estado', role: 'status' });
  let tentativas = 0, ocupado = false;

  const arquivos = ex.arquivos ? tx(ex.arquivos) : {};
  const dados = Object.keys(arquivos).length ? h('details', { class: 'ficha-dados' }, h('summary', {}, icone('camadas'), L('Dados da missão', 'Mission data')),
    Object.entries(arquivos).map(([nome, txt]) => h('div', {}, h('p', {}, h('code', {}, nome)), nome.endsWith('.csv') ? h('pre', { class: 'amostra', tabindex: '0', role: 'region', 'aria-label': nome }, txt.split('\n').slice(0, 6).join('\n')) : campos(txt))),
    ex.fonte ? h('p', { class: 'small' }, L('Fonte: ', 'Source: '), tx(ex.fonte)) : null) : null;
  // projeto avançado: as etapas anteriores entram antes, com o código que a pessoa escreveu (ou a solução, se ela viu a resposta)
  const junta = () => (ex.junta || []).map(id => rasc?.aceito(id) ?? tx(c.def.exercicios.find(x => x.id === id).solucao)).map(x => `${x.trimEnd()}\n\n\n`).join('');
  function campos(txt) {
    const j = JSON.parse(txt), p = j.features[0]?.properties || {};
    return h('ul', { class: 'small' }, h('li', {}, L(`${j.features.length} formas do tipo ${j.features[0]?.geometry?.type}`, `${j.features.length} shapes of type ${j.features[0]?.geometry?.type}`)),
      h('li', {}, 'CRS: ', j.crs?.properties?.name || 'EPSG:4326'), Object.entries(p).map(([k, v]) => h('li', {}, h('code', {}, k), L(', por exemplo ', ', for example '), String(v))));
  }

  // o teste que falhou fica junto da saída, e não na faixa do rodapé: no celular a faixa cobriria o código
  const teste = h('div', { class: 'teste-falho' });
  const cenaDoLado = c.ilustra();
  if (mapa && cenaDoLado) cenaDoLado.hidden = true;
  limpar(lado).append(cenaDoLado, h('div', { class: 'bancada-mapa' }, mapa?.el, h('div', { class: 'saida-bloco' }, h('p', { class: 'saida-rot' }, L('Saída', 'Output')), saida, teste)));
  const refazer = h('button', { class: 'btn alt mini', type: 'button', onclick: () => { ed.valor = tx(ex.base); rasc?.guardar(ex.id, null); som('virar'); ed.area.focus(); } }, icone('volta'), L('Recomeçar', 'Reset'));
  corpo.append(h('div', { class: 'cod' }, dados, ed.el, progresso));
  ed.el.querySelector('.ed-simbolos').append(refazer);
  principal.title = L('Ctrl + Enter também roda', 'Ctrl + Enter also runs');
  ed.area.addEventListener('focus', () => corpo.closest('.foco')?.classList.remove('rodou'));
  ed.area.addEventListener('keydown', e => { if (e.key === 'Enter' && (e.ctrlKey || e.metaKey)) { e.preventDefault(); if (!principal.disabled) principal.click(); } });

  function mostrarSaida(r) {
    // sem nada impresso, um mapa vazio só empurraria o erro para baixo: ele dá lugar à cena
    if (mapa) { mapa.el.hidden = !!r.erro && !r.camadas?.length; if (cenaDoLado) cenaDoLado.hidden = !mapa.el.hidden; }
    limpar(teste).append(prova(r) || '');
    limpar(saida).append(r.saida ? h('pre', { class: emTabela(r.saida) ? 'saida-tabela' : null }, r.saida.replace(/\n$/, '')) : r.erro ? null : h('p', { class: 'saida-vazia' }, L('O código rodou e não escreveu nada.', 'The code ran and printed nothing.')),
      r.erro ? h('div', { class: 'saida-erro' }, r.erro.msg ? h('pre', {}, `${r.erro.linha ? `${L('linha', 'line')} ${r.erro.linha} · ` : ''}${r.erro.tipo}: ${r.erro.msg}`) : null) : null);
    if (mapa && r.camadas) mapa.desenhar(r.camadas, { prensa: true });
    ed.area.scrollLeft = 0;
    // no celular as peças se recolhem e o resultado sobe para junto do código, que continua à vista
    corpo.closest('.foco').classList.add('rodou');
  }
  // no celular a tela para onde cabem o fim do código e a saída inteira, logo acima da faixa da resposta
  function rolar() {
    const behavior = document.documentElement.classList.contains('sem-movimento') ? 'auto' : 'smooth';
    if (!matchMedia('(max-width: 900px)').matches) { scrollTo({ top: 0, behavior }); return; }
    const bloco = lado.querySelector('.saida-bloco').getBoundingClientRect(), faixa = corpo.closest('.foco').querySelector('.foco-rodape').offsetHeight;
    scrollTo({ top: Math.max(0, scrollY + Math.max(lado.getBoundingClientRect().top - innerHeight * .34, Math.min(bloco.top - 100, bloco.bottom - innerHeight + faixa + 46))), behavior });
  }
  // o caso escondido que falhou, com o que a função devolveu e o que se esperava
  function prova(r) {
    if (!av || !r.ok || r.verifica === -1) return null;
    if (r.nota?.veio) return h('dl', { class: 'prova' }, [[L('Teste que falhou', 'Failed test'), r.nota.chamada], [L('Devolveu', 'Returned'), r.nota.veio], [L('Esperado', 'Expected'), r.nota.quer]].map(([a, b]) => h('div', {}, h('dt', {}, a), h('dd', {}, h('code', {}, b)))));
    if (r.quebra) return h('dl', { class: 'prova' }, h('div', {}, h('dt', {}, L('No teste, o Python parou', 'In the test, Python stopped')), h('dd', {}, h('code', {}, r.nota?.chamada ? `${r.nota.chamada}\n${r.quebra}` : r.quebra))));
    return null;
  }
  function semPython() {
    // Sem rede ou navegador antigo: dá para seguir lendo a solução comentada e o resultado
    c.mostrarRetorno(false, L('O Python não abriu aqui', 'Python did not open here'), L('Pode ser a conexão. Tente de novo ou siga vendo a solução comentada; a missão conta do mesmo jeito.', 'It may be your connection. Try again, or go on by reading the explained solution; the mission still counts.'),
      h('div', { class: 'acoes esq' }, h('button', { class: 'btn alt mini', type: 'button', onclick: () => { c.limparRetorno(); mostrarSolucao(); c.acertou(null); } }, L('Ver a solução e seguir', 'See the solution and go on'))));
  }
  const mostrarSolucao = () => { c.aoVerSolucao?.(); if (!corpo.querySelector('.solucao')) corpo.append(h('div', { class: 'solucao' }, h('p', { class: 'pista-rot' }, L('Solução comentada', 'Explained solution')), trecho(sol))); };

  async function executar() {
    if (ocupado || c.feito()) return;
    ocupado = true; principal.disabled = true; c.limparRetorno();
    progresso.textContent = L('Preparando o Python… na primeira vez, demora um pouco.', 'Getting Python ready… the first time takes a moment.');
    const r = await rodar({ pacotes: ex.pacotes || [], arquivos, junta: junta(), antes: ex.antes ? tx(ex.antes) : '', codigo: ed.valor, provas: ex.provas ? tx(ex.provas) : '', verifica: tx(ex.verifica).map(v => v.teste) }, () => { progresso.textContent = L('Rodando…', 'Running…'); });
    ocupado = false;
    if (!corpo.isConnected) return;
    progresso.textContent = '';
    principal.disabled = false;
    if (r.falha) { semPython(); return; }
    mostrarSaida(r);
    if (r.ok && r.verifica === -1) { som('prensa'); rasc?.aceitar(ex.id, ed.valor); if (ex.exporta) c.aoExportar?.({ junta: junta(), codigo: ed.valor, saida: r.saida, svg: svgSolto(mapa.el.querySelector('svg')) }); c.acertou(ex.certo); ed.area.readOnly = true; rolar(); return; }
    tentativas++;
    const v = r.ok ? tx(ex.verifica)[r.verifica] : null;
    const fb = v ? v.fb : traduzErro(r.erro);
    c.errou(null, r.ok ? `teste${r.verifica}` : r.erro.tipo);
    c.mostrarRetorno(false, r.ok ? L('Rodou, mas ainda não responde', 'It ran, but does not answer yet') : L(`Parou${r.erro.linha ? ` na linha ${r.erro.linha}` : ''}`, `Stopped${r.erro.linha ? ` at line ${r.erro.linha}` : ''}`), fb,
      tentativas >= 3 && !corpo.querySelector('.solucao') ? h('div', { class: 'acoes esq' }, h('button', { class: 'btn alt mini', type: 'button', onclick: () => { mostrarSolucao(); corpo.querySelector('.solucao .trecho').focus(); } }, L('Ver a solução comentada', 'See the explained solution'))) : null);
    rolar();
    anunciar(L('Ainda não. A explicação está no rodapé.', 'Not yet. The explanation is at the bottom.'));
  }
  botao(L('Rodar o código', 'Run the code'), executar);
}
