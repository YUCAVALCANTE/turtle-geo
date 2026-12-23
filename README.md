# Turtle.geo

**Read the map. Code the world.**
Jogo educacional gratuito e open source da [Code Fauna](https://yucavalcante.com/code-fauna/): geoprocessamento com Python, do primeiro par de coordenadas a um atlas publicado, em português e inglês.

**Jogar:** [yucavalcante.com/turtle-geo](https://yucavalcante.com/turtle-geo/) · **Ementa:** [/ementa/](https://yucavalcante.com/turtle-geo/ementa/) · **Aulas para ler:** [/aulas/](https://yucavalcante.com/turtle-geo/aulas/)

## O jogo

O atlas das comunidades brasileiras está incompleto. Com a tartaruga-verde Turtle, o siri maria-farinha Siri e a peixe-boi Dona Iara, você percorre costa, mangue, serra, cidade e rio e imprime uma página por mundo. O Python é de verdade: roda no navegador, com Shapely, pyproj, GeoPandas, NetworkX e NumPy, sem instalar nada.

No ar: **os 10 mundos**, com 40 lições, 10 missões e 151 exercícios.

| Mundo | Lugar | O que se aprende |
| --- | --- | --- |
| 01 Compass | O farol e a bússola | latitude, longitude, ordem dos eixos, caixa envolvente |
| 02 Distance | A jangada e o quilômetro | grau em km, haversine, unidades, precisão do GPS |
| 03 Shapes | O contorno do mangue | ponto, linha e polígono, área, geometria inválida, predicados |
| 04 Projections | A serra na folha plana | projeção, CRS e EPSG, reprojetar, distorção de área |
| 05 Layers | A feira das camadas | GeoDataFrame, filtros, dado ausente, proveniência |
| 06 Crossing | O posto de saúde | predicados, buffer, junção espacial, duplicatas |
| 07 Colors | O casario colorido | contagem e taxa, classes, paletas, legenda |
| 08 Routes | O rio é a estrada | grafos, caminho mais curto, tempo simulado, interdição |
| 09 Satellite | A mata vista de cima | raster, resolução, NDVI, limiar |
| 10 Expedition | A última página do atlas | pergunta, dados abertos, validação, README e projeto final |

**Como é jogar:** cada lição vem em tela focada, um passo por vez, com cartões, perguntas, bancadas (fincar pinos, arrumar cantos de um polígono, comparar projeções, achar o raio de um buffer, escolher rotas de barco, cortar um índice de vegetação) e missões com código. O projeto final dá nota por uma rubrica de quatro critérios, com mínimo de 75, e entrega o atlas para baixar: roteiro em Python, mapa em SVG, README e dados. Há pistas em três degraus, XP e níveis, revisão espaçada, diagnóstico, caderno, carimbos e certificado com código de validação.

## Dados e créditos

- **Sedes municipais** (AC, RJ, RN, RR e SE, 371 municípios): repositório [kelvins/municipios-brasileiros](https://github.com/kelvins/municipios-brasileiros), licença MIT, a partir do IBGE, acesso em 23/12/2026. Recorte em `ferramentas/fontes/municipios-5-estados.csv`.
- **Contorno do Brasil e do mundo:** simplificado para o jogo; não serve para medir divisas.
- **Serviços, comunidades, municípios da serra, portos e a imagem de satélite** são fictícios e estão marcados assim no jogo. Nenhum dado identifica pessoas.
- **Python no navegador:** [Pyodide](https://pyodide.org) 0.27.2 (MPL-2.0), carregado do jsDelivr só quando uma lição tem código.
- **Bibliotecas ensinadas:** Shapely, pyproj, GeoPandas, NetworkX e NumPy, cada uma com a própria licença aberta.
- **Arte:** xilogravura de cordel feita para o jogo, gerada por `ferramentas/arte/`.

## Para desenvolver

```
python3 -m http.server 8765
npm i --no-save playwright axe-core
node testes/e2e.js http://localhost:8765/
node testes/jogo.mjs http://localhost:8765/
node testes/conta.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
```

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para saber onde fica cada coisa, [ACESSIBILIDADE.md](ACESSIBILIDADE.md) para a auditoria e [AUDITORIA-UIUX.md](AUDITORIA-UIUX.md) para o que foi reprovado e refeito no desenho.

A referência oficial do currículo é o GDD, no hub da Code Fauna: [docs/gdd/turtle-geo.md](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/turtle-geo.md).

## Licenças

- Código: [GNU AGPL-3.0](LICENSE). Conteúdo, textos e arte: [CC BY-NC-SA 4.0](LICENSE-CONTEUDO).
- Fontes (Alfa Slab One, Source Sans 3, JetBrains Mono): SIL Open Font License, em `fontes/`.
- supabase-js 2.119.2 (só para a conta opcional): MIT, em `js/vendor/`.
- Nomes e logos da Code Fauna seguem a [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).
