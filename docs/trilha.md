# Trilha — notas de código

Código em `site/trilha/index.html`. Trilha de 9 peças: duas pessoas no mesmo aparelho, contra o
computador (3 níveis), desafio do dia e online. Rodada única; sem tempo por jogada.

| Assunto | Onde |
|---|---|
| Pontos, vizinhos e os 16 moinhos | `geo`: anel 0 por fora, 8 pontos por anel em sentido horário; ímpares ligam os anéis |
| Regras (jogadas, moinho, voo, fim) | `regras()`: `jogadas` já vem com a peça tirada (`{f, t, r}`); `fim` é visto na vez de quem joga |
| Fim por falta de captura | `LIMITE_QUIETO` (30 lances) e `LIMITE_TRES` (20, quando alguém está com 3 peças); ganha quem tem mais peças |
| Computador | `pensa`, num Web Worker montado com `toString()`: `geo`, `regras`, `pensa` e `seeded` precisam ser autocontidas |
| Toque na tela | `toque`: a mesma função para quem joga aqui e para o anfitrião aplicar o toque do convidado |
| Desafio do dia | `posicaoDo` (4 peças de cada, sem moinho nem duas numa linha com a terceira livre), `startDaily`, `endDaily` |
| Online | seção "Online", copiada do ConectCor; `ROOM_PREFIX` é `enigmario-trilha-v1-` |

## Medidas

- O médio vence o fácil 20 a 0; o difícil vence o médio 7 a 2 (1 empate), com até 0,85 s por lance no PC.
- Nos desafios 1 a 20, o difícil no lugar da pessoa vence o médio 18 vezes e empata 2: dá para vencer.

## Ao implementar

- Mexer em `posicaoDo`, `seeded` ou no médio troca o desafio de hoje.
- O anfitrião guarda a seleção e a jogada pela metade (`sel`, `pend`) no estado, que vai para todos: a plateia vê o que está sendo escolhido.
- O convidado só manda `{a:'tap', i}`, `concede` e `takeSeat`; o anfitrião confere a vez em `hostAction` e o ponto em `toque`.
- O PeerJS não está no `CORE` do `sw.js`: só é baixado ao criar ou entrar numa sala (a página de privacidade diz isso).
