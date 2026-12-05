# O Labirinto das Noivas: plano

## 1. Pesquisa: já existe uma base pronta?

Procurei projetos abertos no GitHub feitos para criar jogos no estilo Pokémon:

| Projeto | O que é | Serve? |
|---|---|---|
| **Monster Tamer** (devshareacademy/monster-tamer) | Jogo "tipo Pokémon" feito em Phaser 3 para navegador, licença MIT, com batalha, captura com bola, NPCs, diálogos, músicas e sons | **Escolhido.** É o mais completo, roda no navegador e a licença permite usar |
| Grid Engine (Annoraaq/grid-engine) | Só o movimento em quadradinhos (andar de casa em casa) | Peça pequena, já vem implícita na base escolhida |
| NewBark | Motor estilo Pokémon em MelonJS | Protótipo inicial, parado |
| Godot Open RPG / OpMon / PokeArch | Projetos em Godot | Precisariam instalar programa; o navegador é mais prático pra festa |
| Pokémon Essentials, disassemblies | Usam arte original da Nintendo | Descartados: não dá pra usar a arte deles |

**O que aproveitamos do Monster Tamer:** o motor (Phaser 3), a ideia de cenas separadas para mundo / batalha / diálogo, o mago e a menina do pacote de personagens (a menina vira noiva: vestido branco e véu), sons de passos, de golpe e de fuga, e as três músicas (tema, aventura, batalha).

**O que é novo:** tela dividida para dois times, labirinto, escuridão com raio de visão, noivos para capturar, magos com perguntas, ferramentas (tocha e picareta), pedras e a saída.

## 2. Como o jogo funciona

- **Tela dividida:** time da esquerda e time da direita jogam **ao mesmo tempo**, cada um com seu controle, no **mesmo labirinto** (mesmo desenho, cópias separadas). Quem chegar primeiro na saída vence.
- **Escuridão:** começa enxergando só um círculo pequeno em volta da noiva (como nas cavernas escuras). Cada tocha aumenta o círculo.
- **Noivos (formato novo, escolhido depois):** cada noivo fica parado no caminho do labirinto, como os treinadores dos jogos Pokémon. Quando a noiva entra no campo de visão dele, aparece um "!" e ele vem até ela. Começa a **aventura** daquele noivo: falas, narração e perguntas de **SIM/NÃO** ou de alternativas. Errou: espera uns segundos e tenta de novo. Uma aventura pode terminar com uma **luta** curta (a noiva cansa o noivo e joga a aliança). No fim o time ganha um **prêmio** e o noivo passa a **seguir a noiva** em fila.
- **Prêmios:** **tocha** (aumenta a visão), **picareta** (quebra a pedra que bloqueia o caminho), **bússola** (seta que aponta para o próximo noivo ou para o altar) ou um prêmio da vida real escrito em texto (ex.: "Um brinde com as madrinhas!"), que aparece na tela final.
- **Magos:** opcionais, ficam em becos sem saída. Fazem uma pergunta de múltipla escolha e dão um prêmio.
- **Ordem garantida:** o noivo que dá a picareta sempre fica antes da pedra que bloqueia o caminho, então o jogo nunca trava.
- **Saída:** é um altar. Ele só abre quando todos os noivos (ou o número escolhido) estiverem seguindo a noiva.
- **Boneco personalizado:** o Noivo 1 já usa um boneco feito a partir de uma foto (`boneco: 'eu'`). Dá pra fazer o mesmo para os outros noivos.

## 3. Como jogar no dia

- Um notebook ligado na TV, com Chrome. Abrir o arquivo `jogo-das-noivas.html` (funciona sem internet).
- Dois controles ligados no notebook (USB ou Bluetooth). Primeiro controle = time da esquerda, segundo = time da direita.
- Sem controle, dá pra jogar no teclado: esquerda usa W A S D + F (confirmar) e G (voltar); direita usa as setas + K (confirmar) e L (voltar).

## 4. O que é personalizável (arquivo `config.js`)

- Nomes dos times.
- Lista de noivos: nome e foto de cada um (a foto aparece na batalha).
- Perguntas dos magos: pergunta, alternativas e qual é a certa.
- Regras: quantos noivos precisa capturar para abrir a saída, tamanho do labirinto, raio de visão.

## 5. O que preciso de você

1. Modelo do controle (você disse que manda depois).
2. Nomes e fotos dos noivos.
3. Perguntas para os magos (pode ser sobre os casais).
4. Nome dos dois times.
