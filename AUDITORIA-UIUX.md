# Auditoria de UI/UX · Turtle.geo

Régua: a experiência comum da Code Fauna (jogo na raiz, um passo por vez, retorno claro) com identidade só deste jogo. Quem desenha não aprova: cada rodada foi olhada por um crítico que recebeu apenas as capturas, no computador e no celular, e a linha do GDD sobre a arte.

## Identidade

- **Técnica:** xilogravura de cordel. Cada desenho tem duas chapas, a preta (matriz) e a de cor, impressas uma sobre a outra, como as camadas de um mapa. Seis tintas ao todo.
- **O mapa é um lugar:** um mar que serpenteia entre as terras, com a rota tracejada passando pelas lições. A cena de cada mundo ganha cor quando ele abre.
- **Bichos de verdade:** tartaruga-verde (Turtle), maria-farinha (Siri) e peixe-boi-marinho (Dona Iara), na mesma gravura.
- **Por dentro também:** carimbos de madeira para classificar, régua entalhada para ajustar valores, rosa dos ventos para andar no mapa, varal de folhetos no lugar de painel de atalhos, areia da praia como faixa de baixo.

## O que foi reprovado e refeito

| Rodada | Reprovado | Como ficou |
| --- | --- | --- |
| Amostra do jogo | 11 de 12 telas: cena solta na lição, bancadas com cara de formulário, resposta errada escondida | cena ao lado da folha, bancadas em duas colunas, retorno sempre visível na faixa de baixo |
| Jogo montado, 1ª | Mapa com terra e mar do mesmo azul; no celular, pontas de costa soltas | terra em papel cru com praia; no celular, uma ilha inteira por mundo |
| Jogo montado, 1ª | Ementa com vidro, pílulas e ícones de aplicativo | página nova, com os mesmos papéis, cenas e bichos do jogo |
| Jogo montado, 1ª | Classificar em doze caixinhas iguais; mata em vermelho na imagem de satélite; código rolado para o lado depois de rodar; faixa de baixo riscando o texto | carimbos de madeira, água azul e mata verde, código volta ao começo, espuma que cobre o que passa por baixo |
| Jogo montado, 2ª | Areia que acabava em degrau; céu esfumaçado na ementa do celular | praia contínua; céu e mar em tinta chapada |
| Jogo montado, 3ª | Nome de comunidade em cima do círculo do raio; letras mordidas na lista de etapas; casario em cima do poste | nome procura lugar longe do ponto dos outros, rota redesenhada, cena menor no celular |
| Conferência final | nada | aprovado para publicar |

## Fluxo e retorno

- Um passo por vez, progresso no alto e o botão principal sempre no mesmo lugar. Erro diz o que aconteceu e como corrigir; a pergunta errada volta no fim.
- Erros do Python aparecem traduzidos, com a mensagem original embaixo.
- Certo e errado têm sinal (✓ e ✗) além da cor.

## Celular e 320 px

Nada rola de lado a 320 px. O mapa abre um mundo por vez, a bancada vem antes da legenda e, depois de rodar o código, a saída sobe para junto dele. Detalhes em [ACESSIBILIDADE.md](ACESSIBILIDADE.md).

## Limites conhecidos

- Linhas de código longas rolam para o lado no editor; uma seta avisa que há mais.
- As aulas abertas são só em português, com um resumo em inglês no fim.
