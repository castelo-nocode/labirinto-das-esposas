# O Labirinto das Noivas

Um jogo no estilo dos RPGs antigos de Game Boy Color, feito para uma festa de noivas.
Dois times jogam ao mesmo tempo, cada um com um controle, com a tela dividida na TV. Cada time
anda por um labirinto escuro e encontra os noivos pelo caminho. Cada noivo tem a sua aventura,
com falas, perguntas de SIM/NÃO ou de alternativas e, às vezes, uma luta. Com todos os noivos
seguindo a noiva, o altar abre. O primeiro time a chegar lá vence, e então rolam os créditos.

Tem também uma versão de celular, com uma noiva só e controles na tela.

## Como jogar

- **Na TV (dois times):** abra `dist/jogo-das-noivas.html` no Chrome. Funciona sem internet.
- **No celular:** abra `dist/jogo-celular.html`.

Antes de começar, clique na tela ou aperte uma tecla uma vez. O navegador só libera o som depois disso.

| Ação | Controle | Teclado (time esquerdo / direito) |
| --- | --- | --- |
| Andar | direcional ou analógico | W A S D / setas |
| Confirmar | A | F / K |
| Voltar | B | G / L |
| A noiva fala uma frase | X ou Y | E / O |
| Modo festa (globo de discoteca) | L1 ou R1 | P |
| Testar e calibrar controles (no título) | − (SELECT) | T |
| Trocar os lados (no título) | Y | Tab |

## Como personalizar

Quase tudo fica em `config.js`: nomes dos times, os noivos e as aventuras deles, os prêmios,
os magos e as perguntas, as frases da noiva e os créditos. Depois de editar, gere de novo os
arquivos jogáveis:

```
python3 tools/build.py
```

As músicas da festa e dos créditos já vêm no jogo (`festa.musica` e `creditos.musica` no `config.js`,
arquivos em `assets/`). Para trocar só num computador, use os botões "Festa" e "Créditos" da tela
de título: o arquivo escolhido fica guardado no navegador e passa na frente do que vem no jogo.

A página `roteiro/index.html` traz o roteiro para os noivos montarem a sua aventura com a ajuda de uma IA.

## Pastas

- `src/` — o código do jogo (Phaser 3)
- `assets/` — imagens, músicas e sons já prontos para o jogo
- `tools/` — scripts que geram os desenhos e sons e montam os arquivos de `dist/`
- `fonte_assets/` — imagens e áudios originais usados como base (os áudios grandes ficam fora do git)
- `dist/` — os arquivos jogáveis, gerados por `tools/build.py`
- `roteiro/` — página com o roteiro para os noivos montarem a aventura
- `prints/` — telas do jogo

## Créditos e licenças

- Motor do jogo: [Phaser](https://phaser.io), licença MIT.
- Personagens base, músicas e efeitos sonoros: projeto *Monster Tamer*, da Dev Share Academy,
  licença MIT (veja `fonte_assets/LICENSE-monster-tamer.txt`).
- Fontes: Press Start 2P e VT323, licença SIL Open Font License.
- A batida da festa e a vinheta de encontro foram compostas para este jogo (`tools/festa.py`, `tools/vinheta.py`).
- Música da festa: "MC POZE NOS ANOS 80", do canal PMM. Música dos créditos: "Predador de Perereca (1982)",
  do canal BLOW RECORDS. Não são de licença livre: o uso é só para a festa, sem autorização para redistribuir.
