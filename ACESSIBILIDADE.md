# Acessibilidade · Turtle.geo

Meta: WCAG 2.2 nível AA em todas as páginas (jogo, ementa, aulas abertas e 404).

## O que o teste confere

`testes/acessibilidade.mjs` roda no CI a cada pull request, com axe-core (regras WCAG 2.0, 2.1 e 2.2 A/AA e boas práticas), em três tamanhos: computador, celular e 320 px. Nenhum pull request entra com problema aberto. Além do axe:

- **Rolagem lateral:** nada sai da tela a 320 px (1.4.10).
- **Alvos de toque:** pelo menos 24 por 24 px (2.5.8). Os botões principais têm 44 px ou mais.
- **Foco visível e descoberto:** ao andar com Tab, o elemento em foco nunca fica escondido atrás do topo ou da faixa de baixo (2.4.11).

O nível avançado tem o próprio teste, `testes/mar_alto.mjs`: as mesmas regras em 1440, 768, 390 e 320 px, e um passeio com Tab por todas as ilhas abertas.

## Como o jogo foi pensado

- **Mapas sem mouse:** toda bancada de mapa tem controles em texto (campos de latitude e longitude, botões, listas) que fazem o mesmo que apontar no desenho. O mapa tem descrição.
- **Cor nunca sozinha:** camadas e classes usam trama, traço ou rótulo junto com a cor, e toda legenda diz a unidade.
- **Retorno em texto:** acertos, erros e saída do Python são anunciados a leitores de tela.
- **Movimento:** as animações param com "reduzir movimento" do sistema ou na opção do próprio jogo.
- **Texto maior** e sons desligáveis nos ajustes. Nenhuma tarefa tem limite de tempo.
- **Editor de código:** a tecla Tab não prende o foco, segue para o próximo controle.
- **Idioma:** português e inglês, com o atributo `lang` acompanhando a escolha.

## Limites conhecidos

- O contorno de xilogravura e o papel com textura são decorativos e ficam fora da árvore de acessibilidade.
- Ainda falta teste com pessoas que usam leitor de tela, ampliador ou controle por voz. Enquanto isso não acontecer, o projeto não declara conformidade total.

Achou uma barreira? Abra uma issue dizendo a tela, o aparelho e a tecnologia que você usa.
