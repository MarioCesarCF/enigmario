# Tigres e Cabras — notas de código

Código em `site/tigres-e-cabras/index.html`. Bagh-Chal: 4 tigres contra 20 cabras, nos modos clássico
(um tabuleiro) e duplo (dois tabuleiros, cada um é cabra num e tigre no outro). Mesmo aparelho, contra
o computador (3 níveis, para qualquer lado), desafio do dia e online.

| Assunto | Onde |
|---|---|
| Pontos, vizinhos e saltos | `geo`: ponto = linha*5 + coluna; diagonais só nos pontos com linha + coluna par |
| Regras (colocar, mover, pular, fim) | `regras()`: `jogadas` devolve `{f, t, x}` (`f = -1` ao colocar, `x` = cabra capturada); `fim` é visto na vez de quem joga |
| Empate por repetição | `joga`: conta `R.chave` por tabuleiro (`reps`) depois que as 20 cabras entraram; avisa na 2ª, empata na 3ª |
| Computador | `pensa`, num Web Worker montado com `toString()`: `geo`, `regras`, `pensa` e `seeded` precisam ser autocontidas |
| Partida e modo duplo | `G.tabs[t].dono = [jogador das cabras, jogador dos tigres]`; `esperando(p)` diz em quais tabuleiros p ainda joga nesta vez; `G.feitos` guarda os já jogados |
| Toque na tela | `toque(t, i)`: a mesma função para quem joga aqui e para o anfitrião aplicar o toque do convidado |
| Desafio do dia | `ladoDo(n)`: dias ímpares cabras, pares tigres; partida do zero contra o médio, sorteio `dia*1000 + lances` |
| Online | seção "Online", copiada da Trilha; `ROOM_PREFIX` é `enigmario-tigres-v1-`; o modo da sala é o do menu de quem cria |

## Medidas

- O médio vence o fácil dos dois lados (cabras 7 a 0, 1 empate; tigres 8 a 0).
- Difícil contra médio: com as cabras, 1 vitória e 7 empates; com os tigres, 5 vitórias e 3 empates. Até 0,75 s por lance no PC.
- Nos desafios 1 a 16, o difícil no lugar da pessoa nunca perdeu: empata todos de cabras e vence 6 de 8 de tigres. Por isso empate cumpre o desafio.

## Ao implementar

- Mexer em `pensa`, `seeded` ou no médio troca o desafio de hoje.
- O convidado manda `{a:'tap', tb, i}`: o tabuleiro vai em `tb` porque `t` já é o tipo da mensagem (`t:'act'`).
- O anfitrião confere a vez em `hostAction` e o tabuleiro e o ponto em `toque`; `applySnapshot` confere a forma de cada tabuleiro.
- A contagem de repetições fica só no anfitrião (o snapshot não leva `reps`); o aviso vai pronto em `aviso`.
- O PeerJS não está no `CORE` do `sw.js`: só é baixado ao criar ou entrar numa sala (a página de privacidade diz isso).
