# Semáforo de Equações — notas de código

Código em `site/semaforo-de-equacoes/index.html`. Por enquanto só contra a equação do computador:
partida livre (6 chutes) e desafio do dia (você e o computador médio tentam a mesma equação). O duelo
do plano original (cada um esconde uma) e o online ficam para depois.

| Assunto | Onde |
|---|---|
| Regras (valor de um lado, precedência, divisão exata) | `avaliar`: conta em Number e refaz em BigInt se passar do inteiro seguro |
| Cores do chute | `colorir`: verdes primeiro, amarelos da esquerda para a direita, cópias a mais vermelhas |
| Equação do computador | `gerar`: sempre "conta = resultado", sem operando 0, ×1, ÷1, 1^, ^1; expoente até 12 |
| Computador médio | `palpite` + `jogarPC`, num Web Worker montado com `toString()`: as seis funções (`avaliar`, `colorir`, `gerar`, `palpite`, `seeded`, `jogarPC`) precisam ser autocontidas |
| Desafio do dia | `secretaDo`, `startDaily`, `salvaDia`; uma chance por dia, chutes salvos em `semaforo-de-equacoes.dia` |

## Por que o computador não enumera tudo

São 4,6 milhões de equações válidas de 9 casas; só as expressões de 7 casas levam 40 s no Node.
O `palpite` faz busca em profundidade com sorteio só no espaço "conta = resultado" e recomeça com o
dobro de fôlego, porque um começo ruim ("98^97…") prende a busca. Medido em 300 desafios: acerta 95%
em até 6 chutes, 4,5 na média, pior partida inteira 0,8 s no PC.

O médio esquece os amarelos de propósito. Usando todas as dicas, acertava em 3,9 chutes e ficava
difícil demais de vencer. Um nível difícil é só trocar `confere` por `colorir(eq, g)` igual a `c`.

## Ao implementar

- Mexer em `gerar` (ou em `seeded`) troca a equação de hoje e a de todos os dias seguintes.
- O computador do desafio tem semente própria (`dia * 104729`): a mesma sequência de chutes para todos.
- O desafio só é fechado (`fim`) quando o computador já jogou; se a pessoa sair antes, `jogaComputador` salva mesmo assim.
- O chute da pessoa não precisa ser conta válida (regra do jogo). Só a equação escondida precisa.
