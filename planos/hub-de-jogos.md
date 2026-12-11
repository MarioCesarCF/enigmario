# hub-de-jogos — Site único para os jogos de raciocínio

**Estado:** `planejado`, Fase 1 em andamento · 2026-12-11

## Pedido

Um site que reúne o ConectCor e os jogos desta pasta, com caminho para monetizar no futuro.
Pronto (1ª versão) quando: o site está no ar em domínio próprio com 3 jogos jogáveis, dois deles com
desafio do dia, funcionando no celular e no computador, e medindo se as pessoas voltam.

## Classificação

Natureza: feature + infra · Toca: site novo, ConectCor, deploy, domínio · Dado externo: hospedagem e
registro de domínio · Nível: completo

## Contexto lido

- `README.md` e `*/planos/plano-inicial.md`: os 11 jogos têm só regras e plano, **nenhum tem código**; cada pasta é um repo local com 1 commit e sem remote
- `../liga-cores`: ConectCor pronto e publicado; todos os caminhos são relativos, então funciona em qualquer subpasta sem mudar o código
- `../liga-cores/sw.js`: já separa o cache por prefixo, pensado para vários jogos no mesmo endereço
- `../godspire`: React + Vite, RPG, partida salva no aparelho (some se mudar de endereço)
- **Referência:** `../liga-cores/index.html` — visual e estrutura que o hub e os jogos copiam

## Decisões

Q1, Q4 e Q8 confirmadas por Mario em 2026-12-11. As outras são recomendações, ainda sem confirmação.

| # | Pergunta | Decisão |
|---|---|---|
| Q1 | Um repo só ou um por jogo? | ✅ um repo só (`D:/meus_projetos/enigmario`) para o hub, com uma pasta por jogo. Um deploy, um domínio, e os repos atuais só têm plano, então juntar agora não custa nada. Muda a regra atual de "cada pasta é um repo" |
| Q2 | Jogos da estreia | ➡️ ConectCor + Passeio do Cavalo + Semáforo de Equações (solo primeiro, duelo depois). Os dois novos têm desafio do dia e não dependem de achar adversário |
| Q3 | Nome e domínio | ✅ Enigmário (Mario, 2026-12-11). Domínio próprio só quando sair da fase de teste; `enigmario.com.br` estava sem registro nesse dia. Sem "Jogo do Diabo", "Plano do Diabo" ou Netflix em nome, texto, endereço ou palavra-chave |
| Q4 | Hospedagem | ✅ GitHub Pages enquanto for teste, sem monetizar. Só `site/` é publicado, mas o repositório precisa ser público no plano grátis. Trocar (Cloudflare Pages) antes de ter anúncio |
| Q5 | GodSpire | ➡️ fora do catálogo e no endereço atual. No máximo um link "outros projetos" no rodapé |
| Q6 | Público | ➡️ geral/família, sem se apresentar como site infantil. Sem login e sem coletar dados pessoais |
| Q8 | Desafio do dia | ✅ um por jogo, contra o computador. ➡️ igual para todos, tentativas livres no dia, conta em qual delas venceu; nível médio |
| Q7 | Quando pôr anúncio | ➡️ só depois do portão da Fase 4 |

**Premissas:** HTML, CSS e JS sem build, como o ConectCor; cada jogo continua autônomo, sem lib
compartilhada; textos em português; nenhum servidor nem banco na 1ª versão.

**Pendências:** nenhuma. A divisão do Semáforo ficou exata em cada ÷ (Mario, 2026-12-11).

## Estrutura

Só `site/` vai para o ar; `planos/`, `docs/` e `CLAUDE.md` ficam fora dela para não serem publicados.

```
enigmario/
├── site/
│   ├── index.html  estilo.css  favicon.svg
│   ├── sobre/  privacidade/
│   └── conectcor/        um jogo por pasta
├── docs/                 notas de código de cada jogo
└── planos/
```

## Execução

### Fase 1 — Hub no ar com o ConectCor

1. [x] `CLAUDE.md` e `.claude/settings.json` — a partir de `devkit/templates/`
2. [x] `site/conectcor/` — copiar de `liga-cores` sem mudar `ROOM_PREFIX`; link "todos os jogos" só na tela inicial
3. [~] `site/index.html` — catálogo; só entra jogo que já funciona. Divergiu: sem filtros enquanto houver menos de 5 jogos
4. [x] `site/sobre/index.html` e `site/privacidade/index.html`. Falta um contato, quando houver e-mail do site
5. [ ] `sitemap.xml`, `robots.txt` e imagem de compartilhamento por jogo (dependem do domínio)
6. [x] GitHub Pages — `.github/workflows/publicar.yml`, a cada push na main: https://mariocesarcf.github.io/enigmario/
7. [ ] `liga-cores/index.html` — aviso do endereço novo, preservando `?sala=`; o endereço antigo continua no ar

### Fase 2 — Desafio do dia em todos os jogos

Contra o computador em cada um:

| Jogo | Desafio do dia |
|---|---|
| ConectCor | uma rodada contra o computador médio (feito) |
| Semáforo de Equações | os dois tentam a mesma equação secreta; ganha quem acertar em menos chutes |
| Passeio do Cavalo | duelo: os dois movem o mesmo cavalo, sem repetir casa; quem ficar sem saída perde. O passeio completo continua como modo solo (feito) |
| Trilha, Tigres e Cabras | partida contra o computador a partir de uma posição sorteada |
| Quadrado Mágico, Cerca | não têm adversário natural: corrida contra o tempo do computador. Decidir na vez deles |

- [x] `site/conectcor/index.html` — desafio do dia, tentativas, sequência e compartilhar

8. [x] `site/passeio-do-cavalo/index.html` — itens 1 a 7 do plano dele, mais o duelo da tabela acima. O desafio do dia é o duelo; o passeio solo tem recorde por tabuleiro
9. [x] `site/semaforo-de-equacoes/` — partida livre com 6 chutes e desafio do dia. Divergiu: o computador sempre esconde "conta = resultado" e não enumera as equações (são 4,6 milhões); ver `docs/semaforo-de-equacoes.md`. Duelo e online ficam para depois
10. [x] nos dois. No Semáforo é uma chance por dia (depois de jogar, a resposta é conhecida) e empatar com o computador também vence. Copiar do ConectCor o desafio igual para todos, a sequência de dias e o botão de compartilhar o resultado sem entregar a resposta
11. [x] `site/index.html` — mostrar quais desafios de hoje já foram feitos (mesmo endereço, então lê o `localStorage` dos jogos)
12. [~] nos três — feito no Passeio do Cavalo e no Semáforo; falta o ConectCor. Regras em texto na página, com exemplo: é o que o Google lê
13. [ ] **Estreia:** divulgar

### Fase 3 — Crescer o catálogo, um jogo por vez

14. [x] `site/trilha/` — regras clássicas, 3 níveis, desafio do dia com posição sorteada e online (Mario pediu o online já nesta versão). Rodada única; fim por 30 lances sem captura; ver `docs/trilha.md`
15. [ ] `quadrado-magico/`
16. [x] `site/tigres-e-cabras/` — clássico e duplo, 3 níveis para qualquer lado, online e desafio do dia. O desafio mudou em relação à tabela da Fase 2: partida do zero contra o médio, com o lado alternando por dia (empate cumpre); empate na 3ª repetição; ver `docs/tigres-e-cabras.md`
17. [ ] `cerca/`
18. [ ] Reordenar o resto pelo que os números mostrarem. Muralha, Janggi, Gomoku Cego e Pirâmide ficam por último; Torre segue parada até ter regras

### Fase 4 — Monetizar

**Portão:** 5 jogos ou mais, 300 visitantes por dia durante 30 dias e pelo menos 15% voltando na
semana seguinte. São metas iniciais, para ajustar com dados reais. Sem passar, o trabalho é melhorar
os jogos, não pôr anúncio.

19. [ ] Anúncio no catálogo e entre partidas, nunca durante a jogada; sem personalização
20. [ ] `privacidade/index.html` e aviso de consentimento atualizados para a rede escolhida
21. [ ] Apoio voluntário ou versão sem anúncio por pagamento único
22. [ ] Testar um jogo em portal (CrazyGames ou Poki), lendo antes a cláusula de exclusividade

O portão de retorno exige medir quem volta: o Web Analytics da Cloudflare não identifica visitantes.
Contar localmente (dias jogados no `localStorage`) e enviar só o total anônimo, decidido na Fase 2.

## Riscos

| Risco | O que fazer |
|---|---|
| Origem no programa | Trilha, Tigres e Cabras, Passeio do Cavalo e Quadrado Mágico são clássicos. Muralha, ConectCor, Janggi e Pirâmide vêm do programa: nome, arte e texto próprios, e consulta a um advogado antes de ganhar dinheiro com eles |
| ECA Digital (Lei 15.211/2025) | Vale também para jogo com acesso provável por menores: sem anúncio por perfil e sem caixa de recompensa. Reler a lei na Fase 4 |
| Online entre aparelhos | Conexão direta falha em algumas redes e mostra o IP de um jogador ao outro. Serve para amigos por link; não abrir partida com desconhecidos sem servidor |
| Tentar fazer os 11 de uma vez | Um jogo por vez; a estreia não espera o catálogo completo |
| Aprovação no AdSense | Não é garantida; texto original e navegação completa ajudam |

## Verificação

- Comandos: `python -m http.server 8765 --directory site` e abrir `http://localhost:8765`
- Roteiro manual:
  1. 375px: abrir o catálogo, entrar em cada jogo e voltar.
  2. Instalar o ConectCor pelo endereço novo e abrir sem internet; conferir que o catálogo não quebra.
  3. Criar sala no endereço antigo e entrar pelo novo.
  4. Desafio do dia igual em dois aparelhos, e trocando à meia-noite de Brasília.

## Revisão

- Nenhuma página pública cita o programa ou a Netflix.
- O `sw.js` de um jogo não apaga o cache de outro.
