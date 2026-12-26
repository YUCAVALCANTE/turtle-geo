# Como contribuir

1. Abra uma issue contando o que quer mudar (erro de conteúdo, tradução, acessibilidade, ideia de lição).
2. Faça um fork, crie uma branch com nome descritivo e mande um pull request para a `main`.
3. Onde fica cada coisa:
   - lições e missões: `ferramentas/mundos/m01.py` a `m10.py` (rode `python3 ferramentas/gerar_conteudo.py` para regravar `conteudo/jogo/`);
   - nível avançado: `ferramentas/avancado/a01.py` a `a13.py` (rode `python3 ferramentas/gerar_avancado.py`); `python3 testes/avancado.py` confere soluções, outras respostas aceitas e erros conhecidos;
   - códigos das missões: `python3 testes/solucoes.py` confere cada solução com as bibliotecas instaladas (`pip install shapely pyproj geopandas networkx`);
   - ementa: textos em `ementa/fonte/` e `python3 ferramentas/gerar_ementa.py`;
   - aulas abertas: `python3 ferramentas/gerar_aulas.py` (títulos de busca em `ferramentas/aulas_seo.py`);
   - página do jogo e 404: `python3 ferramentas/gerar_pagina.py`; arte: `python3 ferramentas/arte/gerar_arte.py`;
   - o jogo: `js/jogo/`, `js/python/` e `css/jogo.css`.
4. Sirva a pasta (`python3 -m http.server 8765`), instale `npm i --no-save playwright axe-core` e rode os testes do README. O check `conteudo` do CI precisa passar.

Regras de conteúdo: todo texto em português e inglês; toda distância, área e legenda diz a unidade; dado inventado aparece como inventado; três pistas por exercício (pergunta, onde olhar, exemplo resolvido); cor nunca como único sinal; tudo jogável só com teclado. O currículo segue o GDD do Turtle.geo no hub da Code Fauna: mudanças de currículo começam lá.

Ao contribuir, você concorda em licenciar o código sob AGPL-3.0 e o conteúdo sob CC BY-NC-SA 4.0.
