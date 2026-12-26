# Turtle.geo

**Read the map. Code the world.**
Jogo educacional gratuito e open source da [Code Fauna](https://yucavalcante.com/code-fauna/): geoprocessamento com Python, do primeiro par de coordenadas a um atlas publicado, em português e inglês.

**Jogar:** [yucavalcante.com/turtle-geo](https://yucavalcante.com/turtle-geo/) · **Ementa:** [/ementa/](https://yucavalcante.com/turtle-geo/ementa/) · **Aulas para ler:** [/aulas/](https://yucavalcante.com/turtle-geo/aulas/)

## O jogo

O atlas das comunidades brasileiras está incompleto. Com a tartaruga-verde Turtle, o siri maria-farinha Siri e a peixe-boi Dona Iara, você percorre costa, mangue, serra, cidade e rio e imprime uma página por mundo. O Python é de verdade: roda no navegador, com Shapely, pyproj, GeoPandas, NetworkX e NumPy, sem instalar nada.

No ar: **os 10 mundos**, com 40 lições, 10 missões e 151 exercícios, e o **nível avançado**, o Mar Alto, com 13 missões e 75 exercícios.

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

## O Mar Alto: nível avançado

Depois do atlas, o mar fica fundo. Em `#/mar-alto` há treze ilhas à noite, cada uma com um caso inteiro: a pessoa escreve funções de verdade, e o jogo as testa com dados que ela não viu. É opcional.

| Ilha | Abre com | O que se pratica |
| --- | --- | --- |
| O arquivo sem etiqueta | Mundo 04 | descobrir o CRS que falta, `set_crs` e `to_crs`, datum |
| Quanto a projeção mente | Mundo 04 | distorção medida de escala, área e forma; projeção sob medida |
| A cerca que se cruza | Mundo 03 | geometria inválida, `make_valid`, sobreposição de lotes |
| A tabela que não casa com o mapa | Mundo 05 | chaves, zeros à esquerda, homônimos, conferência da junção |
| Metade do bairro está na várzea | Mundo 06 | interpolação por área e mapa dasimétrico |
| O índice que poupa conta | Mundo 06 | grade de busca, `STRtree`, vizinho mais próximo |
| O mapa que engana | Mundo 07 | taxa instável, suavização bayesiana, problema da unidade de área |
| Mancha ou acaso? | Mundo 07 | vizinhança, índice de Moran, teste por embaralhamento |
| Adivinhar entre os pluviômetros | Mundo 09 | IDW, validação espacial em blocos, onde não estimar |
| Subir custa mais que descer | Mundo 08 | grafo com sentido, cobertura, localização de postos |
| O pixel ganha endereço | Mundo 09 | transformação afim, NDVI com nuvem, matriz de confusão |
| Outra pessoa chega ao mesmo número? | Mundo 10 | hash, semente, contrato de dados, rastro |
| Carta do Mar Alto | Mundo 10 | projeto aberto com quatro perguntas à escolha e rubrica própria |

- Uma ilha abre quando o mundo ligado a ela termina, em qualquer ordem. Nada do avançado tranca o curso.
- Dá XP na primeira visita. **Não conta** no percentual, nos carimbos nem no certificado, que continuam só com as 50 lições e missões.
- O progresso fica na chave `avancado`, ao lado de `licoes`, e acompanha a conta. O rascunho de cada código fica só no aparelho.

## Dados e créditos

- **Sedes municipais** (AC, RJ, RN, RR e SE, 371 municípios): repositório [kelvins/municipios-brasileiros](https://github.com/kelvins/municipios-brasileiros), licença MIT, a partir do IBGE, acesso em 23/12/2026. Recorte em `ferramentas/fontes/municipios-5-estados.csv`.
- **Contorno do Brasil e do mundo:** simplificado para o jogo; não serve para medir divisas.
- **Números do Mar Alto:** cadastros, casos, chuvas, rios e imagens são inventados para o exercício.
- **Serviços, comunidades, municípios da serra, portos e a imagem de satélite** são fictícios e estão marcados assim no jogo. Nenhum dado identifica pessoas.
- **Python no navegador:** [Pyodide](https://pyodide.org) 0.27.2 (MPL-2.0), carregado do jsDelivr só quando uma lição tem código.
- **Bibliotecas ensinadas:** Shapely, pyproj, GeoPandas, NetworkX, pandas e NumPy, cada uma com a própria licença aberta.
- **Arte:** xilogravura de cordel feita para o jogo, gerada por `ferramentas/arte/`.

## Para desenvolver

```
python3 -m http.server 8765
npm i --no-save playwright axe-core
node testes/e2e.js http://localhost:8765/
node testes/jogo.mjs http://localhost:8765/
node testes/conta.mjs http://localhost:8765/
node testes/acessibilidade.mjs http://localhost:8765/
node testes/mar_alto.mjs http://localhost:8765/       # o nível avançado: missões, progresso antigo, conta e telas
```

Veja [CONTRIBUTING.md](CONTRIBUTING.md) para saber onde fica cada coisa, [ACESSIBILIDADE.md](ACESSIBILIDADE.md) para a auditoria e [AUDITORIA-UIUX.md](AUDITORIA-UIUX.md) para o que foi reprovado e refeito no desenho.

A referência oficial do currículo é o GDD, no hub da Code Fauna: [docs/gdd/turtle-geo.md](https://github.com/YUCAVALCANTE/code-fauna/blob/main/docs/gdd/turtle-geo.md).

## Licenças

- Código: [GNU AGPL-3.0](LICENSE). Conteúdo, textos e arte: [CC BY-NC-SA 4.0](LICENSE-CONTEUDO).
- Fontes (Alfa Slab One, Source Sans 3, JetBrains Mono): SIL Open Font License, em `fontes/`.
- supabase-js 2.119.2 (só para a conta opcional): MIT, em `js/vendor/`.
- Nomes e logos da Code Fauna seguem a [política de marca](https://github.com/YUCAVALCANTE/code-fauna/blob/main/MARCA.md).
