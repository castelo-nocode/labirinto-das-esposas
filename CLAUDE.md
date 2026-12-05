# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## O projeto

"O Labirinto das Esposas": jogo de festa no estilo Game Boy Color, em Phaser 3, sem bundler nem npm.
Dois times jogam ao mesmo tempo em tela dividida na TV (`index.html`). Há também uma versão de
celular com uma noiva só e botões na tela (`index-solo.html`). Textos do jogo, comentários e
documentação são em português do Brasil; mantenha assim.

## Comandos

- **Gerar os arquivos jogáveis:** `python3 tools/build.py`. Escreve `dist/jogo-das-noivas.html` e
  `dist/jogo-celular.html`, cada um em um único arquivo que funciona sem internet. Rode depois de
  qualquer mudança em `src/`, `config.js` ou `assets/`. Os arquivos de `dist/` são versionados e são
  o que se abre no dia da festa.
- **Desenvolver:** sirva a raiz por HTTP (ex.: `python3 -m http.server`) e abra `index.html` ou
  `index-solo.html`. Nesse modo os assets vêm de `assets/`.
- **Regerar imagens e sons:** `tools/make_assets.py` gera os assets a partir de `fonte_assets/` e
  sobrescreve os arquivos em `assets/`. Os outros scripts geram peças isoladas: `meu_boneco.py`,
  `boneco_ogro.py`, `boneco_bruno.py` e `esposas.py` fazem bonecos, `festa.py` a batida padrão da festa
  e `vinheta.py` a vinheta de encontro. Eles precisam de Pillow e, para áudio, de `ffmpeg`.
- Não há testes, lint nem package manager. Para conferir sintaxe, use `node --check src/<arquivo>.js`.

## Arquitetura

- **Ordem de carga:** os scripts são clássicos (sem módulos). A ordem está no bloco
  `<!--BUILD:SCRIPTS-->` de cada HTML. Cada arquivo é uma IIFE que publica globais em `window`:
  `CONFIG`, `Input`, `G` (constantes de tela e helpers de texto e caixa), `Maze`, `Match`, `Music`,
  `Scenes`, `WorldScenes`, `UIScenes`, `ControlesScene`, `Songs`, `Disco` e `DiscoScene`. Um arquivo
  novo precisa entrar nesse bloco nos **dois** HTML. O celular carrega também `src/touch.js`.
- **Build:** `tools/build.py` troca o bloco `BUILD:SCRIPTS` pelo código embutido e gera
  `window.ASSET_DATA` com todos os arquivos de `assets/` em base64. Sempre carregue assets por
  `window.ASSET(nome)`, nunca pelo caminho `assets/...`. Fotos citadas em `foto:` no `config.js` são
  embutidas por `window.PHOTO`. Todo arquivo em `assets/` aumenta o tamanho de `dist/`.
- **Modo solo:** `window.SOLO = true` (só em `index-solo.html`) muda `G.W`, cria apenas
  `WorldScenes[0]` e `UIScenes[0]` em `src/main.js` e liga todas as teclas a uma noiva só. Ao mexer em
  layout ou input, confira as duas versões.
- **Cenas por time:** `World` (`src/world.js`, o labirinto) e `UI` (`src/ui.js`, status, diálogos,
  aventuras, luta e quiz dos magos) são instanciadas uma vez por time (`world0/world1`, `ui0/ui1`),
  cada uma em sua metade da tela. Elas compartilham o estado da partida em `window.Match`, criado em
  `src/scenes-menu.js`. `Maze.generate` (`src/maze.js`) gera um único labirinto por semente, e cada
  time joga numa cópia dele. A ordem dos noivos garante que a picareta aparece antes da pedra.
- **Música:** `Music` (`src/scenes-menu.js`) toca as faixas do Phaser e decide entre labirinto e
  batalha conforme o `Match`. `Songs` (`src/disco.js`) toca a festa e os créditos por `<audio>`:
  primeiro o arquivo escolhido no título (salvo no IndexedDB), senão `CONFIG.festa.musica` ou
  `CONFIG.creditos.musica`. `CONFIG.festa.bpm` sincroniza as luzes da festa. O navegador só libera o
  som depois de um gesto do usuário, e `src/main.js` cuida disso, inclusive no iPhone.
- **Controles:** `src/input.js` unifica teclado e gamepad por time (`Input` e `TeamInput`). Os
  números dos botões do controle ficam em `CONFIG.controle`. A cena `controles` testa e calibra os
  controles.

## Conteúdo

Quase toda a personalização fica em `config.js`: times, noivos (boneco, prêmio, passos da
`aventura`), magos, regras, frases, festa e créditos. O formato dos passos está documentado no
próprio arquivo. `roteiro/index.html` é uma página à parte, para os noivos escreverem as aventuras
com ajuda de uma IA. Ao adicionar sons ou imagens de terceiros, registre a licença no README
(a base vem do Monster Tamer, licença MIT, em `fonte_assets/LICENSE-monster-tamer.txt`).
