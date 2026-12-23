// Gera os ícones em PNG e a imagem de compartilhamento (Open Graph, 1200 × 630), que é a própria abertura do jogo.
// Uso: python3 -m http.server 8765 & node ferramentas/gerar_imagens.js http://localhost:8765/
const { chromium } = require('playwright');
const base = process.argv[2] || 'http://localhost:8765/';
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1200, height: 630 }, bypassCSP: true, reducedMotion: 'reduce' });
  await p.goto(base + '?lang=pt');
  await p.waitForSelector('.capa');
  await p.addStyleTag({ content: 'html, body { background: #7fb3c9 !important; } .topo, .capa-cartela, .varal, .atlas, .rodape-jogo { display: none !important; } .capa-turtle { right: 6% !important; left: auto !important; }' });
  await p.evaluate(() => document.fonts.ready);
  await p.waitForTimeout(500);
  await p.screenshot({ path: 'img/og.png' });
  for (const [arq, t, mascara] of [['favicon-48', 48], ['apple-touch-icon', 180, 1], ['icone-192', 192], ['icone-512', 512], ['icone-maskable-512', 512, 1]]) {
    const q = await b.newPage({ viewport: { width: t, height: t } });
    const lado = mascara ? 'width:80%;height:80%;margin:10%' : 'width:100%;height:100%';
    await q.setContent(`<body style="margin:0;background:${mascara ? '#f3ead6' : 'transparent'}"><img src="${base}img/icone.svg" style="${lado};display:block"></body>`);
    await q.waitForTimeout(150);
    await q.screenshot({ path: `img/${arq}.png`, omitBackground: !mascara });
    await q.close();
  }
  await b.close();
})();
