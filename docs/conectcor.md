# ConectCor — notas de código

Jogo de tabuleiro em um único `index.html` (sem build, sem dependências locais) para jogar em
família: mesmo aparelho, contra o computador (3 níveis) ou online pela internet.
Código em `site/conectcor/`; os caminhos abaixo são relativos a essa pasta. A versão antiga segue em
https://mariocesarcf.github.io/conectcor/ (repo `../liga-cores`) e conversa com esta no modo online.

## Stack, contra os defaults

| Assunto | O default que não vale aqui | O que este projeto usa |
|---|---|---|
| Estrutura | framework, bundler, vários arquivos | um `index.html` com CSS e JS embutidos |
| Online | servidor próprio, WebSocket | WebRTC P2P via PeerJS (CDN unpkg, versão fixada); o aparelho de quem cria a sala é o anfitrião e roda o jogo |
| PWA | framework de PWA, build | `manifest.webmanifest` + `sw.js` à mão; ícones em `icons/` gerados por `icons/gerar_icones.py` (Pillow: `python icons/gerar_icones.py icons`). Página: rede primeiro; ícones e PeerJS: cache primeiro. Arquivo novo que precise funcionar offline entra em `CORE` no `sw.js` e sobe `CACHE` (`hub-conectcor-vN`) |
| Solucionador / IA | código no thread principal | `solveBoard` e `aiThink` rodam num Web Worker montado com `fn.toString()`: precisam ser autocontidas (sem usar nada de fora delas) |

## Onde olhar

| Assunto | Onde |
|---|---|
| Tabuleiros (mapas em texto) | `BOARDS` em `index.html` — `.` livre, `#` pedra, espaço fora, letra minúscula = peça pronta |
| Desafio do dia | `startDaily`, `endDaily`, `renderDaily` em `index.html`. `DAY` só existe durante o desafio e guarda o `cfg` da pessoa, que volta em `renderSetup()` |
| Online (sala, anfitrião, convidado) | seção "Online" em `index.html` (`createRoom`, `hostAction`, `applySnapshot`) |

`index.html` passa de 60 KB: leia por seção (`Grep` pelo título do bloco, `Read` com `offset`/`limit`).

## Ao implementar

- Toda mudança de estado no anfitrião passa por `render()`, que agenda o envio do estado (`queueSnap`). Convidado nunca muda o estado do jogo: manda `netAct` e espera o estado de volta.
- Dados vindos da rede são não confiáveis: valide índices/cores (ver `setProofFromNet`) e escape nomes com `esc`.
- O jogo se chamava "Liga Cores": `ROOM_PREFIX` (`ligacores-v1-`) e a chave `ligacores.cfg` do localStorage ficam com o nome antigo de propósito (trocar quebra salas entre versões e apaga as configurações salvas).
- Tabuleiro novo muda a ordem dos desafios do dia (`dailyBoard` embaralha `BOARDS`): publique e aceite que o de hoje troca.
- Sorteio no começo da partida usa `rnd()`, não `Math.random()`, senão o desafio deixa de ser igual para todos.
- Tabuleiro novo com peças prontas: confira com `solveBoard` que começa com solução.
