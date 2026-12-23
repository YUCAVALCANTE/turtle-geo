// Turtle.geo · ementa: só a troca de idioma. O conteúdo inteiro já está no HTML, nas duas línguas.
(function () {
  'use strict';
  var CHAVE = 'code-fauna-idioma'; // a mesma do jogo e do hub
  function ler() { try { return localStorage.getItem(CHAVE); } catch (e) { return null; } }
  function definir(l) {
    var id = l === 'en' ? 'en' : 'pt';
    document.documentElement.lang = id === 'en' ? 'en' : 'pt-BR';
    document.querySelectorAll('[data-pt]').forEach(function (el) { el.textContent = el.getAttribute('data-' + id); });
    document.querySelectorAll('[data-aria-pt]').forEach(function (el) { el.setAttribute('aria-label', el.getAttribute('data-aria-' + id)); });
    document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.setAttribute('aria-pressed', String(b.dataset.setLang === id)); });
    document.title = document.body.getAttribute('data-titulo-' + id);
    try { localStorage.setItem(CHAVE, id); } catch (e) { /* sem armazenamento: vale só nesta visita */ }
  }
  document.querySelectorAll('[data-set-lang]').forEach(function (b) { b.addEventListener('click', function () { definir(b.dataset.setLang); }); });
  definir(new URLSearchParams(location.search).get('lang') || ler() || ((navigator.language || 'pt').toLowerCase().indexOf('pt') === 0 ? 'pt' : 'en'));
})();
