# Passeio do Cavalo — notas de código

Código em `site/passeio-do-cavalo/index.html`. Três jeitos de jogar com o mesmo tabuleiro: passeio
completo (solo), duelo (contra o computador ou duas pessoas) e desafio do dia (um duelo).

| Assunto | Onde |
|---|---|
| Tabuleiros | `BOARDS`: `.` livre, `#` pedra, espaço fora |
| Começos permitidos | `starts` em `parseBoard`: com casas a mais de uma cor, só dá para começar nela |
| Dica do passeio | `solveTour`, num Web Worker montado com `toString()`: precisa ser autocontida |
| Quem ganha o duelo | `winningMoves`: conta exata por emparelhamento, instantânea até no 8×8; não precisa de busca |
| Níveis | `aiMove`. O médio só calcula até o fim com `MID_SEES` casas livres ou menos; é o botão para deixá-lo mais fácil ou difícil |
| Desafio do dia | `dailyOf`, `startDaily`, `endDaily`; tabuleiros em `DAILY_BOARDS` |

## Ao implementar

- Tabuleiro novo: confira com `solveTour` que **todo** começo de `starts` tem passeio completo.
- Contra o computador, quem começa é escolhido para a pessoa sempre ter como vencer (`placeDuel`).
- No desafio o computador usa sorteio com semente: a mesma sequência de jogadas dá sempre a mesma resposta.
- Mexer em `DAILY_BOARDS` ou `BOARDS` pode trocar o desafio de hoje.
- O desenho do cavalo existe em dois lugares: `KNIGHT` e `icons/gerar_icones.py`. A arte do catálogo é outra cópia.
