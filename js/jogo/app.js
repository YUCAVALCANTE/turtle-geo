// Turtle.geo: entrada do jogo. O endereço raiz abre o jogo: uma folha comprida de cordel com a Turtle no mar, o varal de
// folhetos (revisão, caderno, coleção, diagnóstico) e o mapa dos 10 mundos. Mundo por fazer mostra só a chapa preta;
// ao abrir, a cor é impressa. Telas: #/, #/licao/<id>, #/revisao, #/caderno, #/colecao, #/diagnostico, #/certificado,
// e o nível avançado em #/mar-alto e #/mar-alto/<id> (mar-alto.js).
import { aindaFechada } from './cuidados.js';
import { t, tx, L, setLang, getLang } from './i18n.js';
import { h, anunciar, limpar, rico, icone, bicho, cena, reagir, cliqueSeparado } from './ui.js';
import * as E from './estado.js';
import { abrirLicao, nomeNivel } from './licao.js';
import { nivelPorXP, calibracao } from './logica.js';
import { folhetoRevisao, telaRevisao } from './revisao.js';
import { secaoConquistas, calcularConquistas } from './conquistas.js';
import { iniciarConta, botaoConta, usuario, telaDeConsulta } from './conta.js';
import { iniciarMetricas } from './metricas.js';
import { telaCertificado, cursoCompleto } from './certificado.js';
import { registrarBases } from './mapa-dados.js';
import { som, ligarSom, somLigado } from './audio.js';
import { vozDoBicho, ligarVoz, vozLigada } from './voz.js';
import { aberta, carregarIndice, carregarMissao, garrafa, noite, rascunhos, secaoCaderno, secaoColecao, telaMarAlto } from './mar-alto.js';
import { andarNoMapa } from './caminho.js';

const raiz = document.getElementById('app');
const CHAVE_IDIOMA = 'code-fauna-idioma'; // a mesma da ementa e do hub: o idioma acompanha a pessoa
let C = null, encerrarTela = null;

async function carregarConteudo() {
  const base = new URL('../../conteudo/jogo/', import.meta.url);
  const pega = async u => { const r = await fetch(new URL(u, base)); if (!r.ok) throw new Error(u); return r.json(); };
  const [j, avancado] = await Promise.all([pega('mundos.json'), carregarIndice().catch(() => ({ aguas: [], missoes: [] }))]); // sem o Mar Alto, o curso abre igual
  registrarBases(j.bases);
  const licoes = Object.fromEntries((await Promise.all(j.mundos.map(m => pega(`mundo-${m.numero}.json`)))).flat().map(l => [l.id, l]));
  return { mundos: j.mundos, licoes, ordem: j.mundos.flatMap(m => [...m.licoes, m.desafio]), avancado };
}

function aplicarAjustes() {
  const a = E.estado().ajustes;
  const reduz = matchMedia('(prefers-reduced-motion: reduce)').matches;
  document.documentElement.classList.toggle('texto-maior', !!a.textoMaior);
  document.documentElement.classList.toggle('alto-contraste', !!a.contraste);
  const parado = a.animacoes === false || (a.animacoes == null && reduz);
  document.documentElement.classList.toggle('sem-movimento', parado);
  ligarSom(a.sons !== false);
  ligarVoz(a.somBicho ?? a.sons !== false); // quem já jogava sem som continua sem som
}

function idiomaInicial() {
  const url = new URLSearchParams(location.search).get('lang');
  if (url === 'pt' || url === 'en') return url;
  const a = E.estado().ajustes.idioma;
  if (a) return a;
  try { const v = localStorage.getItem(CHAVE_IDIOMA); if (v === 'pt' || v === 'en') return v; } catch { /* sem armazenamento */ }
  return /^pt/i.test(navigator.language || '') ? 'pt' : 'en';
}

function trocarIdioma(l) {
  setLang(l);
  E.ajustar('idioma', l);
  try { localStorage.setItem(CHAVE_IDIOMA, l); } catch { /* sem armazenamento */ }
  montarTopo();
  rota();
}

// ---------- estado derivado ----------
const feita = id => E.concluida(id);
const totalFeitas = () => C.ordem.filter(feita).length;
// Uma lição abre quando a anterior foi concluída (a primeira está sempre aberta)
const liberada = id => { const i = C.ordem.indexOf(id); return i <= 0 || feita(C.ordem[i - 1]); };
const proxima = () => C.ordem.find(id => !feita(id)) || null;
const mundoDe = id => C.mundos.find(m => m.jogavel && (m.licoes.includes(id) || m.desafio === id));
const rotuloMundo = m => `${t('mundo', { n: m.numero })} · ${tx(m.titulo)}`;

// ---------- topo ----------
const algumSom = () => somLigado() || vozLigada(); // o botão do topo cala tudo; na roda dentada cada um tem o seu
const ICONE_SOM = on => icone(on ? 'som' : 'mudo');
function montarTopo() {
  const topo = document.getElementById('topo');
  const st = E.estado();
  const btnSom = h('button', { class: 'botao-icone', type: 'button', 'aria-pressed': String(algumSom()), 'aria-label': t('sons'), title: t('sons'), onclick: () => {
    const v = !algumSom(); ligarSom(v); ligarVoz(v); E.ajustar('sons', v); E.ajustar('somBicho', v); btnSom.setAttribute('aria-pressed', String(v)); limpar(btnSom).append(ICONE_SOM(v)); if (v) som('ok');
  } }, ICONE_SOM(algumSom()));
  limpar(topo).append(h('div', { class: 'envelope topo-linha' },
    h('a', { class: 'voltar-cf', href: '/code-fauna/', 'aria-label': L('Voltar para a Code Fauna', 'Back to Code Fauna') }, h('span', { 'aria-hidden': 'true' }, '<'), h('span', { class: 'vt', 'aria-hidden': 'true' }, ' Code Fauna')),
    h('a', { class: 'marca', href: '#/', 'aria-label': 'Turtle.geo' }, h('img', { src: 'img/marca.svg', alt: '', width: 36, height: 36, class: 'marca-icone' }), h('span', { class: 'marca-txt', 'aria-hidden': 'true' }, 'Turtle', h('b', {}, '.geo'))),
    h('div', { class: 'controles' },
      h('span', { class: 'pilula xp-pil', title: 'XP' }, h('b', {}, String(st.xp || 0)), ' XP'),
      h('span', { class: 'pilula seq-pil', title: L('Dias seguidos', 'Day streak') }, icone('chama'),
        h('b', {}, String(E.sequencia())), h('span', { class: 'visualmente-oculto' }, L(' dias seguidos', ' day streak'))),
      btnSom,
      h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('ajustes'), title: t('ajustes'), onclick: abrirAjustes }, icone('ajustes')),
      botaoConta(),
      h('div', { class: 'idioma', role: 'group', 'aria-label': 'Idioma / Language' },
        ['pt', 'en'].map(l => h('button', { type: 'button', 'aria-pressed': String(getLang() === l), onclick: () => trocarIdioma(l) }, l.toUpperCase()))))));
}

function abrirAjustes() {
  const a = E.estado().ajustes;
  const voltar = document.activeElement;
  const caixa = (rotulo, valor, aoMudar) => h('label', { class: 'ajuste' },
    h('input', { type: 'checkbox', checked: valor, onchange: e => { aoMudar(e.target.checked); aplicarAjustes(); montarTopo(); } }), h('span', {}, rotulo));
  let confirmar = false; const separado = cliqueSeparado();
  const apagar = h('button', { class: 'btn perigo mini', type: 'button', onclick: e => {
    if (!separado(e)) return;
    if (!confirmar) { confirmar = true; apagar.textContent = t('apagarQ'); return; }
    E.limparProgresso(usuario()?.id); rascunhos.apagar(); anunciar(t('apagado')); fechar(); montarTopo(); rota();
  } }, usuario() ? L('Apagar meu progresso neste aparelho e na conta', 'Delete my progress on this device and in the account') : t('apagarProgresso'));
  const fechar = () => { dlg.close(); dlg.remove(); if (voltar?.isConnected) voltar.focus?.(); };
  const dlg = h('dialog', { class: 'ajustes', 'aria-labelledby': 'aj-t' },
    h('div', { class: 'aj-cab' }, h('h2', { id: 'aj-t' }, t('ajustes')), h('button', { class: 'botao-icone', type: 'button', 'aria-label': t('fechar'), onclick: () => fechar() }, icone('errado'))),
    caixa(L('Sons do jogo', 'Game sounds'), somLigado(), v => { E.ajustar('somBicho', vozLigada()); E.ajustar('sons', v); }),
    caixa(L('Som do bicho', 'Animal sounds'), vozLigada(), v => { E.ajustar('somBicho', v); if (v) { ligarVoz(true); vozDoBicho(); } }),
    caixa(t('textoMaior'), !!a.textoMaior, v => E.ajustar('textoMaior', v)),
    caixa(t('contraste'), !!a.contraste, v => E.ajustar('contraste', v)),
    caixa(t('animacoes'), !document.documentElement.classList.contains('sem-movimento'), v => E.ajustar('animacoes', v)),
    caixa(L('Métricas anônimas', 'Anonymous metrics'), a.metricas !== false, v => E.ajustar('metricas', v)),
    h('p', { class: 'small aj-nota' }, L('Contam, sem nome nem conta, em que passo as pessoas param e que erro mais confunde, para melhorar as lições. Nada do que você digita é enviado. Com “Não rastrear” ligado no navegador, nada sai.', 'They count, with no name or account, where people stop and which mistake confuses most, to improve the lessons. Nothing you type is sent. With “Do Not Track” on in your browser, nothing is sent.')),
    h('hr'), apagar);
  dlg.addEventListener('cancel', e => { e.preventDefault(); fechar(); });
  document.body.append(dlg);
  dlg.showModal();
}

// ---------- a folha comprida ----------
const idsMundo = m => [...m.licoes, m.desafio];
const completo = m => idsMundo(m).every(feita);
const chapa = (nome, classe = '', chapas = ['cor', 'matriz']) => chapas.map(c => h('img', { class: `chapa-${{ cor: 'cor', matriz: 'preta', terra: 'terra' }[c]} ${classe}`, src: `img/mapa/${nome}-${c}.svg`, alt: '', decoding: 'async' }));

function telaInicio() {
  const st = E.estado();
  const prox = proxima();
  const def = prox ? C.licoes[prox] : null;
  const m = prox ? mundoDe(prox) : null;
  const nv = nivelPorXP(st.xp || 0);
  const feitas = totalFeitas();
  const comecou = feitas > 0 || Object.values(st.licoes).some(l => l.passo > 0);
  const conq = calcularConquistas(C, st);
  const turtle = bicho('turtle', 'capa-turtle');
  turtle.addEventListener('pointerenter', () => reagir(turtle, 'feliz'));
  turtle.addEventListener('click', () => { reagir(turtle, 'festa'); vozDoBicho(); });

  const capa = h('section', { class: 'capa', 'aria-labelledby': 'jr-t' },
    h('div', { class: 'capa-fundo', 'aria-hidden': 'true' }, chapa('abertura-d', 'so-d'), chapa('abertura-m', 'so-m')),
    turtle,
    h('div', { class: 'capa-titulo' },
      h('p', { class: 'capa-nome', 'aria-hidden': 'true' }, 'Turtle', h('b', {}, '.geo')),
      h('p', { class: 'capa-sub' }, comecou ? L('Um atlas do Brasil impresso por você, página por página.', 'An atlas of Brazil printed by you, page by page.') : L('Mapas com Python, do zero ao atlas. Dez viagens pelo Brasil com uma tartaruga cartógrafa.', 'Maps with Python, from zero to atlas. Ten journeys through Brazil with a mapmaking turtle.'))),
    h('div', { class: 'capa-cartela' },
      h('p', { class: 'kicker' }, def ? `${rotuloMundo(m)} · ${def.tipo === 'desafio' ? L('Missão', 'Mission') : L(`${def.minutos} min`, `${def.minutos} min`)}` : L('Os 10 mundos concluídos', 'All 10 worlds complete')),
      h('h2', { id: 'jr-t' }, def ? tx(def.titulo) : L('O atlas está inteiro!', 'The atlas is complete!')),
      def ? h('a', { class: 'btn primario grande', href: `#/licao/${prox}` }, comecou ? L('Continuar a jornada', 'Continue the journey') : L('Começar a jornada', 'Start the journey'))
        : h('a', { class: 'btn primario grande', href: '#/certificado' }, L('Ver o certificado', 'See the certificate')),
      h('div', { class: 'capa-nivel' },
        h('div', { class: 'barra-xp', role: 'progressbar', 'aria-label': L('XP até o próximo nível', 'XP to next level'), 'aria-valuemin': '0', 'aria-valuemax': String(nv.faixa), 'aria-valuenow': String(nv.dentro) }, h('i', { style: `width:${Math.round((nv.dentro / nv.faixa) * 100)}%` })),
        h('p', { class: 'small' }, h('b', {}, L(`Nível ${nv.nivel}`, `Level ${nv.nivel}`)), ` · ${nomeNivel(nv.nivel)}`, h('br'), L(`${feitas} de ${C.ordem.length} lições feitas`, `${feitas} of ${C.ordem.length} lessons done`)))));

  const folheto = (ic, titulo, txt, href, acao) => h('section', { class: 'folheto' }, icone(ic, 'fo-ic'), h('h2', {}, titulo), h('div', { class: 'fo-corpo' }, h('p', {}, txt), h('a', { class: 'btn alt mini', href }, acao)));
  const nConq = conq.filter(c => c.ganha).length;
  const varal = h('div', { class: 'varal' }, [
    folhetoRevisao(C),
    folheto('livro', L('Caderno', 'Notebook'), L('As palavras e as regras das lições que você já fez.', 'The words and rules from the lessons you have done.'), '#/caderno', L('Abrir o caderno', 'Open the notebook')),
    folheto('medalha', L('Coleção', 'Collection'), L(`${nConq} de ${conq.length} carimbos ganhos.`, `${nConq} of ${conq.length} stamps earned.`), '#/colecao', L('Ver os carimbos', 'See the stamps')),
    folheto('bandeira', L('Já sei um pouco', 'I know a bit'), L('Responda algumas perguntas e comece mais adiante.', 'Answer a few questions and start further on.'), '#/diagnostico', L('Fazer o diagnóstico', 'Take the placement test'))].map(f => h('div', { class: 'fio' }, f)));

  limpar(raiz).append(
    h('div', { class: 'folha-atlas' },
      h('h1', { class: 'visualmente-oculto', tabindex: '-1' }, L('Turtle.geo: geoprocessamento com Python', 'Turtle.geo: geospatial analysis with Python')),
      capa,
      cursoCompleto(C) ? h('a', { class: 'faixa-cert', href: '#/certificado' }, icone('estrela'), L('Você concluiu os 10 mundos. Ver e emitir o certificado', 'You completed all 10 worlds. View and issue the certificate')) : null,
      varal,
      garrafa(C),
      h('h2', { class: 'visualmente-oculto', id: 'mundos-t' }, L('Mapa dos 10 mundos', 'Map of the 10 worlds')),
      h('ol', { class: 'atlas', 'aria-labelledby': 'mundos-t' }, C.mundos.map((x, k) => faixa(x, k, prox))),
      noite(C)),
    rodape());
  andarNoMapa(raiz, C.ordem);
}

// Uma faixa do mapa: o mundo impresso, a cartela com o nome e os cinco marcos na rota
const AGUA = [1, 7, 9], TIRA = ['terra', 'cor', 'matriz'];
function faixa(m, k, prox) {
  const ids = idsMundo(m), n = ids.filter(feita).length;
  const aberta = ids.some(liberada), aqui = ids.includes(prox), fim = completo(m);
  const nn = m.numero;
  const lista = h('ol', { class: 'marcos', id: `marcos-${nn}` }, ids.map((id, i) => marco(id, id === prox, i)));
  const li = h('li', { class: `faixa ${k % 2 ? 'dir' : 'esq'} ${AGUA.includes(k) ? 'agua' : ''} ${aberta ? 'impressa' : 'por-imprimir'} ${aqui ? 'aqui expandida' : ''} ${fim ? 'completa' : ''}` },
    h('div', { class: 'faixa-fundo', 'aria-hidden': 'true' }, chapa(`d${nn}`, 'so-d', TIRA), chapa(`f${nn}`, 'so-m fechada', TIRA), chapa(`m${nn}`, 'so-m aberta', TIRA)),
    cena(m.lugar, 'faixa-cena'),
    h('div', { class: 'cartela' },
      h('h3', {}, h('span', { class: 'cartela-n' }, t('mundo', { n: nn }), h('span', { class: 'cartela-prog' }, ` · ${n}/${ids.length}`)), h('b', {}, tx(m.titulo))),
      h('p', { class: 'cartela-txt' }, tx(m.abertura)),
      h('button', { type: 'button', class: 'btn alt mini so-m-bt', 'aria-expanded': String(aqui), 'aria-controls': `marcos-${nn}`, onclick: e => { const v = li.classList.toggle('expandida'); e.currentTarget.setAttribute('aria-expanded', String(v)); e.currentTarget.textContent = v ? L('Fechar as lições', 'Hide the lessons') : L('Ver as lições', 'Show the lessons'); } }, aqui ? L('Fechar as lições', 'Hide the lessons') : L('Ver as lições', 'Show the lessons'))),
    lista);
  return li;
}

function marco(id, atual, i) {
  const def = C.licoes[id];
  const ok = feita(id), livre = liberada(id), missao = def.tipo === 'desafio';
  const estado = ok ? L('Feita', 'Done') : atual ? L('Próxima parada', 'Next stop') : livre ? L('Aberta', 'Open') : L('Ainda fechada', 'Still locked');
  const pino = h('span', { class: 'marco-pino', 'aria-hidden': 'true' }, atual ? h('span', { class: 'marco-anda' }, bicho('turtle', 'marco-turtle')) : icone(ok ? 'certo' : !livre ? 'cadeado' : missao ? 'bandeira' : 'pino'));
  const corpo = [pino, h('span', { class: 'marco-tira' }, h('b', {}, tx(def.titulo)), h('span', { class: 'marco-estado' }, missao ? L('Missão · ', 'Mission · ') : '', estado))];
  return h('li', { class: `marco p${i + 1} ${ok ? 'feito' : ''} ${atual ? 'atual' : ''} ${livre ? '' : 'trancado'} ${missao ? 'missao' : ''}`, 'data-licao': id },
    livre ? h('a', { href: `#/licao/${id}`, 'aria-current': atual ? 'step' : null }, ...corpo) : h('span', { class: 'marco-corpo' }, ...corpo));
}

function rodape() {
  return h('footer', { class: 'rodape-jogo' }, h('div', { class: 'envelope' },
    h('p', {}, L('Turtle.geo faz parte da Code Fauna: jogos gratuitos e open source para aprender tecnologia.', 'Turtle.geo is part of Code Fauna: free, open-source games to learn technology.')),
    h('p', { class: 'rodape-links' },
      h('a', { href: 'ementa/' }, L('Ementa completa', 'Full syllabus')), ' · ',
      h('a', { href: '/code-fauna/privacidade/' + L('', '#en') }, L('Privacidade', 'Privacy')), ' · ',
      h('a', { href: '/code-fauna/termos/' + L('', '#en') }, L('Termos de uso', 'Terms of use')), ' · ',
      h('a', { href: 'https://github.com/YUCAVALCANTE/turtle-geo' }, 'GitHub'), ' · ',
      h('a', { href: 'https://github.com/YUCAVALCANTE/turtle-geo#dados-e-créditos' }, L('Dados e licenças', 'Data and licences')), ' · ',
      h('button', { type: 'button', class: 'como-link', onclick: abrirAjustes }, L('Apagar progresso', 'Delete progress'))),
    h('p', { class: 'small' }, L('As comunidades, os serviços e os indicadores das missões são inventados. O contorno do Brasil é do Natural Earth.', 'The communities, services and indicators in the missions are invented. The outline of Brazil comes from Natural Earth.'))));
}

// ---------- caderno de conceitos ----------
function telaCaderno() {
  const st = E.estado();
  const cal = calibracao(st.previsoes || []);
  const nomes = [t('certeza1'), t('certeza2'), t('certeza3')];
  const blocos = C.mundos.filter(m => m.jogavel).map(m => {
    const ids = [...m.licoes, m.desafio];
    const termos = ids.filter(feita).flatMap(id => (C.licoes[id].cartoes || []).filter(c => c.termo).map(c => c.termo));
    const regras = ids.filter(feita).map(id => C.licoes[id].diario).filter(Boolean);
    return h('section', { class: 'caderno-mundo' }, cena(m.lugar),
      h('h2', {}, rotuloMundo(m)),
      termos.length ? h('dl', { class: 'termos' }, termos.flatMap(tm => [h('dt', {}, tx(tm.termo)), h('dd', {}, tx(tm.def))]))
        : h('p', { class: 'vazio-txt' }, L('Página em branco: conclua uma lição deste mundo para as palavras aparecerem aqui.', 'Blank page: complete a lesson in this world for its words to show up here.')),
      regras.length ? h('ul', { class: 'regras' }, regras.map(r => rico(r, 'li'))) : null);
  });
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Caderno de conceitos', 'Concept notebook')),
    h('p', { class: 'lead' }, L('As palavras e as regras de cada lição concluída, para consultar quando quiser.', 'The words and rules from each completed lesson, to look up whenever you like.')),
    ...blocos,
    secaoCaderno(C),
    h('section', { class: 'cartao calibracao', 'aria-labelledby': 'cal-t' },
      h('h2', { id: 'cal-t' }, L('Suas previsões', 'Your predictions')),
      cal.total ? h('table', { class: 'tab-dados tab-mini' },
        h('caption', {}, L('Acertos por grau de certeza', 'Hits by level of confidence')),
        h('thead', {}, h('tr', {}, [L('Certeza', 'Confidence'), L('Previsões', 'Predictions'), L('Certas', 'Right')].map(c => h('th', { scope: 'col' }, c)))),
        h('tbody', {}, cal.niveis.map((n, k) => h('tr', {}, h('th', { scope: 'row' }, nomes[k]), h('td', { class: 'num' }, n.total), h('td', { class: 'num' }, n.certas)))))
        : h('p', { class: 'vazio-txt' }, L('Em algumas bancadas você faz uma previsão. Aqui aparece o quanto a sua certeza combina com os acertos.', 'At some benches you make a prediction. This is where you see how well your confidence matches your hits.')),
      cal.surpresas ? h('p', { class: 'small' }, L(`Surpresas que ensinaram (tinha certeza e não era): ${cal.surpresas}.`, `Surprises that taught you (sure, but it wasn't so): ${cal.surpresas}.`)) : null)));
}

function telaColecao() {
  limpar(raiz).append(h('article', { class: 'pagina envelope' },
    h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
    h('h1', { tabindex: '-1' }, L('Coleção', 'Collection')),
    secaoConquistas(C, E.estado()),
    secaoColecao(C)));
}

// ---------- diagnóstico "Já sei um pouco" ----------
// Escolha até onde pular: duas perguntas de cada mundo anterior. Acertando 3 de cada 4, os mundos anteriores ficam concluídos.
function telaDiagnostico(alvo) {
  const jog = C.mundos.filter(m => m.jogavel);
  const k = jog.findIndex(m => m.numero === alvo);
  if (k <= 0) {
    limpar(raiz).append(h('article', { class: 'pagina envelope' },
      h('a', { class: 'voltar', href: '#/' }, '← ', t('voltarMapa')),
      h('h1', { tabindex: '-1' }, L('Já sei um pouco', 'I know a bit')),
      h('p', { class: 'lead' }, L('Se você já trabalha com mapas em Python, pode pular mundos. Responda duas perguntas de cada mundo anterior; acertando 3 de cada 4, eles ficam concluídos e você começa direto no mundo escolhido.', 'If you already work with maps in Python, you can skip worlds. Answer two questions from each earlier world; get 3 out of every 4 right and they are marked complete, so you start straight in the chosen world.')),
      h('ul', { class: 'diag-lista' }, jog.slice(1).map(m => h('li', {}, h('a', { class: 'diag-op', href: `#/diagnostico/${m.numero}` }, cena(m.lugar),
        h('span', {}, h('b', {}, L(`Começar no ${rotuloMundo(m)}`, `Start at ${rotuloMundo(m)}`)), h('span', { class: 'small' }, L(`${(jog.indexOf(m)) * 2} perguntas`, `${jog.indexOf(m) * 2} questions`))))))),
      h('p', { class: 'small' }, L('Errou? Sem problema: nada se perde, e você começa do Mundo 01 com tudo liberado em ordem.', 'Missed some? No problem: nothing is lost, and you start from World 01 in order.'))));
    return null;
  }
  const exs = jog.slice(0, k).flatMap(m => m.licoes.slice(0, 2).map(id => {
    const d = C.licoes[id];
    const ex = (d.exercicios || []).find(e => ['escolha', 'numero'].includes(e.tipo));
    return ex ? { ...ex, _origem: d.titulo, quem: ex.quem || d.quem, pistas: [] } : null;
  })).filter(Boolean);
  let certas = 0;
  return abrirLicao({ id: 'diagnostico', tipo: 'revisao', titulo: { pt: 'Diagnóstico', en: 'Placement test' }, exercicios: exs }, raiz, {
    C, lugar: 'feira', mundo: L('Diagnóstico', 'Placement test'), aoSair: () => { location.hash = '#/'; },
    revisao: {
      aoResponder: (ex, ok) => { if (ok) certas++; },
      aoFim: ({ palco, botao }) => {
        const passou = certas >= Math.ceil(exs.length * 0.75);
        if (passou) {
          const ids = jog.slice(0, k).flatMap(m => [...m.licoes, m.desafio]);
          E.liberarPorDiagnostico(ids, alvo);
          E.ganharXP(10);
        }
        limpar(palco).append(h('section', { class: 'fim-licao' },
          h('p', { class: 'kicker' }, L('Diagnóstico', 'Placement test')),
          h('h2', { tabindex: '-1' }, L(`Você acertou ${certas} de ${exs.length}`, `You got ${certas} of ${exs.length}`)),
          h('p', {}, passou ? L(`Mundos anteriores concluídos. Você começa no Mundo ${alvo}. Se quiser, as lições puladas continuam abertas para rever.`, `Earlier worlds marked complete. You start at World ${alvo}. The skipped lessons stay open if you want to revisit them.`)
            : L('Ainda não deu para pular, e tudo bem: começar do Mundo 01 vai ser rápido para você. As primeiras lições levam poucos minutos.', 'Not enough to skip yet, and that is fine: starting from World 01 will be quick for you. The first lessons take just a few minutes.'))));
        palco.querySelector('h2').focus();
        som(passou ? 'fim' : 'passo');
        botao(passou ? L('Ir para o mapa', 'Go to the map') : L('Começar do Mundo 01', 'Start from World 01'), () => { location.hash = passou ? '#/' : `#/licao/${C.ordem[0]}`; });
      },
    },
  });
}

// ---------- uma missão do Mar Alto ----------
async function abrirAvancada(m) {
  const aqui = location.hash;
  limpar(raiz).append(h('div', { class: 'envelope vazio', role: 'status' }, h('p', {}, L('Chegando à ilha…', 'Reaching the island…'))));
  let def;
  try { def = await carregarMissao(m.id); }
  catch { if (location.hash === aqui) limpar(raiz).append(h('div', { class: 'envelope vazio' }, h('p', {}, t('erroCarregar')), h('button', { class: 'btn primario', type: 'button', onclick: rota }, L('Tentar de novo', 'Try again')))); return; }
  if (location.hash !== aqui) return;
  encerrarTela = abrirLicao(def, raiz, { C, refazer: rota, mundo: tx(def.titulo), avancado: { rascunhos }, aoSair: () => { montarTopo(); location.hash = '#/mar-alto'; } });
  raiz.querySelector('h1')?.focus({ preventScroll: true });
  scrollTo(0, 0);
}

// ---------- rotas ----------
function rota() {
  encerrarTela?.(); encerrarTela = null;
  document.body.classList.remove('em-foco');
  const [, tela, id] = (location.hash || '').match(/^#\/([\w-]+)(?:\/([\w-]+))?/) || [];
  document.title = t('titulo');
  const voltar = () => { location.hash = '#/'; };
  if (tela === 'licao' && C.licoes[id]) {
    if (!liberada(id)) { aindaFechada(); location.replace('#/'); return; }
    const def = C.licoes[id], m = mundoDe(id);
    const i = C.ordem.indexOf(id), prox = C.ordem[i + 1];
    document.title = `${tx(def.titulo)} · Turtle.geo`;
    encerrarTela = abrirLicao(def, raiz, { C, refazer: rota, certificado: () => cursoCompleto(C), mundo: tx(m.titulo), lugar: m.lugar, aoSair: () => { montarTopo(); voltar(); }, proxima: prox ? () => { montarTopo(); location.hash = `#/licao/${prox}`; } : null });
  } else if (tela === 'mar-alto' && C.avancado.missoes.length) {
    const m = C.avancado.missoes.find(x => x.id === id);
    if (id && (!m || !aberta(C, m))) { location.replace('#/mar-alto'); return; }
    document.title = `${m ? tx(m.titulo) : L('O Mar Alto', 'The High Seas')} · Turtle.geo`;
    if (m) { abrirAvancada(m); return; }
    encerrarTela = telaMarAlto(C, raiz, rodape());
  } else if (tela === 'revisao') {
    document.title = `${L('Revisão', 'Review')} · Turtle.geo`;
    encerrarTela = telaRevisao(C, raiz, { aoSair: () => { montarTopo(); voltar(); } });
  } else if (tela === 'diagnostico') {
    document.title = `${L('Diagnóstico', 'Placement test')} · Turtle.geo`;
    encerrarTela = telaDiagnostico(id);
  } else if (tela === 'caderno') {
    document.title = `${L('Caderno de conceitos', 'Concept notebook')} · Turtle.geo`;
    telaCaderno();
  } else if (tela === 'colecao') {
    document.title = `${L('Coleção', 'Collection')} · Turtle.geo`;
    telaColecao();
  } else if (tela === 'certificado') {
    document.title = `${L('Certificado', 'Certificate')} · Turtle.geo`;
    telaCertificado(C, raiz);
  } else telaInicio();
  const foco = raiz.querySelector('h1');
  if (foco) foco.focus({ preventScroll: true });
  scrollTo(0, 0);
}

async function iniciar() {
  E.carregar();
  setLang(idiomaInicial());
  aplicarAjustes();
  montarTopo();
  try { C = await carregarConteudo(); }
  catch { limpar(raiz).append(h('div', { class: 'envelope vazio' }, h('p', {}, t('erroCarregar')), h('button', { class: 'btn primario', type: 'button', onclick: () => location.reload() }, L('Tentar de novo', 'Try again')))); return; }
  addEventListener('hashchange', rota);
  rota();
  iniciarMetricas();
  const aoMudarConta = () => {
    montarTopo();
    const tela = (location.hash.match(/^#\/([\w-]+)/) || [])[1];
    if (!['licao', 'revisao', 'diagnostico'].includes(tela) && !/^#\/mar-alto\/./.test(location.hash)) rota();
  };
  // Chegou progresso da conta ou de outra aba: a tela não é refeita por baixo de quem está respondendo, escrevendo ou navegando nela.
  let quem = usuario()?.id;
  const semAtrapalhar = () => {
    const trocou = quem !== usuario()?.id, foco = document.activeElement, campos = 'input, textarea, select, [contenteditable="true"]';
    quem = usuario()?.id;
    const ocupada = raiz.contains(foco) && (trocou ? foco.matches(campos) : foco !== raiz && !foco.matches('h1'));
    if (ocupada || (!trocou && (!telaDeConsulta() || raiz.querySelector('input[type="text"], textarea, [contenteditable="true"]')))) { montarTopo(); return; }
    const y = scrollY; aoMudarConta(); if (!trocou) scrollTo(0, y);
  };
  E.quandoVierDeFora(() => { aplicarAjustes(); semAtrapalhar(); });
  iniciarConta(semAtrapalhar);
}
iniciar();
