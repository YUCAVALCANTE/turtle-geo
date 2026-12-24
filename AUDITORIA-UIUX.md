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
| Retoques, 1ª | Letreiros pequenos nos mapas do celular; retângulo claro nos cadeados; Brasil como ilha; nomes em cima de caminhos e divisas | folha própria para o celular, com letra, ponto, norte e escala maiores; países vizinhos em volta; nomes que procuram o lugar que menos cobre |
| Retoques, 2ª | Mapas cheios ilegíveis; X do posto escondendo a comunidade; tabela da saída desmanchada em 320 px; trilha sumindo atrás da placa | quando os nomes não cabem, números nos pontos e letras nas regiões, com a lista embaixo; colunas sem quebra; trilha por fora das placas |
| Retoques, 3ª | X fora do centro do alcance; rosa do norte em cima de um município; número em cima da costa em 320 px | X no ponto exato, com a comunidade encostada ao lado; folga para a rosa; número no espaço livre, com fio |
| Retoques, 4ª | Legenda do pino escondida no celular | legenda e tabela do mapa também no celular |
| Retoques, 5ª a 8ª | Números colados na costa ou perto do ponto vizinho; norte e escala com folga desigual; trilha por baixo de duas placas no computador | número procura a própria região e o lado do seu ponto; trilha atravessa no vão entre as placas |
| Retoques, 9ª a 11ª | Texto da escala tocando a barra; em telas de 320 a 360 px a cartela passava da ilha e o botão "Ver as lições" ficava coberto; costa, trilha e placas apertadas nos mundos abertos | placa da escala mais alta; ilha, rota e lições redesenhadas no celular, com espaço para a placa de duas linhas |
| Retoques, 12ª a 14ª | Dois pontos quase no mesmo lugar, um tapando o outro; número lido como nome do alcance; município sem dado com metade do contorno pontilhado; coqueiro espremido na margem | pontos vizinhos lado a lado, com filete claro; número fora do alcance alheio; contorno igual ao dos outros; coqueiro só onde a terra é larga |
| Retoques, 15ª | nada | aprovado para publicar |

## Fluxo e retorno

- Um passo por vez, progresso no alto e o botão principal sempre no mesmo lugar. Erro diz o que aconteceu e como corrigir; a pergunta errada volta no fim.
- Erros do Python aparecem traduzidos, com a mensagem original embaixo.
- Certo e errado têm sinal (✓ e ✗) além da cor.

## Celular e 320 px

Nada rola de lado a 320 px. O mapa abre um mundo por vez, a bancada vem antes da legenda e, depois de rodar o código, a saída sobe para junto dele. Detalhes em [ACESSIBILIDADE.md](ACESSIBILIDADE.md).

## Limites conhecidos

- Linhas de código longas rolam para o lado no editor; uma seta avisa que há mais.
- As aulas abertas são só em português, com um resumo em inglês no fim.
