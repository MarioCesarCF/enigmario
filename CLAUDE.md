# CLAUDE.md — Enigmário

Site que reúne jogos de raciocínio para jogar sozinho, em dupla ou online. No ar em
https://mariocesarcf.github.io/enigmario/; sem domínio próprio.

## Stack, contra os defaults

| Assunto | O default que não vale aqui | O que este projeto usa |
|---|---|---|
| Estrutura | framework, bundler | HTML, CSS e JS sem build. Só `site/` é público; o resto do repo não vai para o ar |
| Jogos | componentes e lib compartilhados | cada jogo é um `site/<jogo>/index.html` autônomo, com `manifest` e `sw.js` próprios. Copie do ConectCor em vez de criar lib |
| Hospedagem | publicar da raiz ou de `/docs` | GitHub Pages pelo workflow `.github/workflows/publicar.yml`, que sobe só `site/`. Fase de teste; trocar antes de ter anúncio |
| Desafio do dia | servidor sorteia | conta feita no aparelho, com semente da data |

## Onde olhar

| Assunto | Onde |
|---|---|
| Plano do site, fases e decisões | `planos/hub-de-jogos.md` |
| Código do ConectCor (referência para os outros) | `docs/conectcor.md` |
| Código do Passeio do Cavalo | `docs/passeio-do-cavalo.md` |
| Código do Semáforo de Equações | `docs/semaforo-de-equacoes.md` |
| Código da Trilha | `docs/trilha.md` |
| Código de Tigres e Cabras | `docs/tigres-e-cabras.md` |
| Regras e planos dos jogos a fazer | `D:/meus_projetos/jogo-do-diabo/<jogo>/` |
| Catálogo | `site/index.html` (visual em `site/estilo.css`, só das páginas do hub) |

## Ao implementar

- Nada em `site/` cita o programa de TV que inspirou os jogos, a Netflix ou "Jogo do Diabo".
- O catálogo só mostra jogo que já funciona.
- Caminhos sempre relativos: o domínio ainda não existe.
- Todos os jogos dividem o mesmo endereço: `CACHE` do `sw.js` é `hub-<jogo>-vN` (o ConectCor antigo, no mesmo github.io, usa `conectcor-`), chaves do `localStorage` começam com `<jogo>.`, e só se apaga cache com o próprio prefixo.
- Todo jogo tem desafio do dia contra o computador, copiado do ConectCor: mesmo `today()` e `localStorage['<jogo>.dia'] = {dia, tent, venceu, seq, ult}`, que o catálogo lê por `data-dia`.
- Mudou o que sai do aparelho (biblioteca externa, medição, anúncio)? Atualize `site/privacidade/`.

## Verificação

```bash
python -m http.server 8765 --directory site   # http://localhost:8765, em duas abas para testar o online
```
