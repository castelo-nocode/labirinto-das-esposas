// =====================================================================
//  CONFIGURAÇÃO DO JOGO — tudo que dá pra personalizar está aqui.
//  Mude só o que está entre aspas ou os números. Salve e recarregue.
// =====================================================================
window.CONFIG = {
  titulo: 'O Labirinto das Noivas',
  nomeDaNoiva: 'Noiva', // nome que aparece na versão de celular (uma noiva só)

  times: [
    { nome: 'Time Rosa', cor: '#ff6f9c' }, // lado esquerdo da tela
    { nome: 'Time Lilás', cor: '#a98bff' }, // lado direito da tela
  ],

  // ---------------------------------------------------------------------
  //  NOIVOS — cada um fica parado no caminho do labirinto, na ordem abaixo.
  //  Quando a noiva chega perto, começa a AVENTURA dele. No fim, o time ganha
  //  o PRÊMIO e o noivo passa a seguir a noiva.
  //
  //  boneco:  'eu' = boneco personalizado; 'ogro' = o Shrek; ou 1 a 6 = bonecos prontos.
  //  foto:    caminho de uma imagem (ex.: 'fotos/rafael.jpg'). Se tiver, aparece no lugar do retrato.
  //  premio:  'tocha' (enxerga mais longe), 'picareta' (quebra pedras),
  //           'bussola' (seta para o próximo objetivo) ou qualquer texto,
  //           que vira um prêmio "da vida real" (ex.: 'Um shot de tequila!').
  //  aventura: lista de passos, na ordem:
  //     'texto'                                  -> o noivo fala
  //     { narrador: 'texto' }                    -> narração (sem nome)
  //     { pergunta: '...', certa: 1 }            -> SIM (1) ou NÃO (2)
  //     { pergunta: '...', opcoes: [...], certa: 3 } -> alternativas (até 4)
  //        (opcional) acertou: 'texto', errou: 'texto'
  //     { luta: true }                           -> mini-batalha, termina com a aliança
  // ---------------------------------------------------------------------
  noivos: [
    {
      nome: 'Nego', boneco: 'eu', foto: '', premio: 'tocha',
      aventura: [
        'Amor?! Que bom que você chegou! Eu me perdi nessa caverna escura...',
        'Mas antes de eu te seguir, preciso saber umas coisas.',
        { pergunta: 'Você me ama mesmo de pijama velho?', certa: 1, acertou: 'Ufa! Então tá tudo certo.', errou: 'Hmm... vou fingir que não ouvi. Pensa melhor!' },
        { pergunta: 'Qual é o meu prato preferido?', opcoes: ['Lasanha', 'Churrasco', 'Sushi', 'Miojo'], certa: 2 },
        'Pega essa TOCHA, eu achei no chão. Agora me leva daqui!',
      ],
    },
    {
      nome: 'Shrek', boneco: 'ogro', foto: '', premio: 'picareta',
      aventura: [
        { narrador: 'Um noivo verde e enorme está sentado na lama, comendo uma cebola.' },
        'Ei! O que vocês estão fazendo no MEU pântano?!',
        { pergunta: 'Vocês vieram buscar o noivo mais cheiroso da festa?', certa: 1, acertou: 'Cheiroso?! Ninguém nunca me disse isso...', errou: 'Então podem voltar por onde vieram!' },
        { pergunta: 'Ogros são cheios de camadas, que nem...', opcoes: ['Uma cebola', 'Um bolo de casamento', 'Um pavê', 'Um véu'], certa: 1, acertou: 'Isso! Camadas! Vocês entendem de ogro.', errou: 'Não, não... pensa em algo que faz chorar.' },
        { pergunta: 'Ele pode levar o burro falante como padrinho?', certa: 2, acertou: 'Tá bom... ele ia falar a cerimônia inteira mesmo.', errou: 'Sério?! Ele não ia calar a boca no altar. Tenta de novo!' },
        'Tá bom, vocês venceram. Levem essa PICARETA: tem uma pedra enorme no caminho.',
      ],
    },
    {
      nome: 'Noivo 3', foto: '', premio: 'tocha',
      aventura: [
        'Você demorou! Eu já tava indo jogar bola.',
        { pergunta: 'Ele pode ir no futebol na véspera do casamento?', certa: 2 },
        { pergunta: 'Quantos anos de namoro a gente tem?', opcoes: ['2', '4', '6', '8'], certa: 3 },
        'Tá bom, eu fico. Mas antes você vai ter que me convencer!',
        { luta: true },
        'Pronto, sou seu! Leva essa TOCHA pra enxergar melhor.',
      ],
    },
    {
      nome: 'Noivo 4', foto: '', premio: 'Um brinde com as madrinhas!',
      aventura: [
        'Parou! Ninguém passa sem responder a pergunta final.',
        { pergunta: 'Você aceita casar comigo?', certa: 1, acertou: 'SIM! O altar está logo ali!', errou: 'Como assim NÃO?! Pensa de novo...' },
        'Bora pro altar! Mas antes, um prêmio pra comemorar.',
      ],
    },
  ],

  // ---------------------------------------------------------------------
  //  FRASES DA NOIVA — apertando o botão X do controle (ou Y), a noiva solta
  //  uma dessas frases num balão, sorteada. Pode pôr quantas quiser.
  //  Teclado: E (time da esquerda) e O (time da direita). Celular: botão 💬.
  // ---------------------------------------------------------------------
  frasesDaNoiva: [
    'Bruno, se eu for na cozinha e a louça não tiver lavada, tu vai panhar!',
    'Exemplo: Amor, a toalha molhada NÃO mora em cima da cama!',
    'Exemplo: Quem deixou a tampa da privada levantada?!',
    'Exemplo: Futebol hoje? Só se for no casamento do teu primo!',
  ],

  // Desculpas que os noivos usam como "ataque" nas lutas.
  ataquesDosNoivos: [
    'Esqueci, amor...',
    'Só mais uma partida!',
    'Tava no futebol.',
    'Não vi a mensagem.',
    'Pergunta pra tua mãe.',
    'Cara de cachorro abandonado',
    'Já tô saindo!',
  ],

  // Magos: ficam em becos sem saída (opcionais). Acertou a pergunta, ganha o prêmio.
  magos: [
    { nome: 'Mago Cupido', recompensa: 'bussola' },
    { nome: 'Mago Véu', recompensa: 'tocha' },
  ],

  // Perguntas dos magos. "certa" é o número da alternativa correta (1, 2, 3 ou 4).
  perguntas: [
    { pergunta: 'Bodas de 25 anos de casamento são bodas de...', alternativas: ['Ouro', 'Prata', 'Diamante', 'Papel'], certa: 2 },
    { pergunta: 'Bodas de 50 anos de casamento são bodas de...', alternativas: ['Ouro', 'Prata', 'Cristal', 'Linho'], certa: 1 },
    { pergunta: 'Bodas de 1 ano de casamento são bodas de...', alternativas: ['Algodão', 'Couro', 'Papel', 'Madeira'], certa: 3 },
    { pergunta: 'No Brasil, depois do casamento, a aliança vai em qual mão?', alternativas: ['Direita', 'Esquerda', 'Tanto faz', 'No pé'], certa: 2 },
    { pergunta: 'Quem tradicionalmente joga o buquê?', alternativas: ['O noivo', 'A sogra', 'A noiva', 'O padre'], certa: 3 },
    { pergunta: 'Quem entra por último na cerimônia tradicional?', alternativas: ['O noivo', 'As daminhas', 'A noiva', 'Os padrinhos'], certa: 3 },
  ],

  regras: {
    noivosParaSair: 'todos', // quantos noivos precisam seguir a noiva para o altar abrir ('todos' ou um número)
    tamanhoLabirinto: 11, // tamanho em "salas" (11 = médio; 8 = curto; 14 = longo)
    visao: [1.6, 2.6, 3.6, 5], // raio de visão em quadradinhos: sem tocha, 1, 2 e 3 tochas
    esperaAoErrar: 3, // segundos de espera depois de uma resposta errada
    semente: 0, // 0 = labirinto novo a cada partida; outro número = sempre o mesmo labirinto
  },

  // Botões do controle (números do navegador). Ajustamos quando soubermos o modelo.
  controle: {
    confirmar: [0], // botão "A"
    voltar: [1], // botão "B"
    start: [9],
    falar: [2, 3], // botões X e Y: a noiva fala uma frase
    festa: [4, 5], // gatilhos L1 e R1: modo festa (globo de discoteca)
  },

  // MODO FESTA (L1 ou R1 no controle, P no teclado, 🪩 no celular)
  // A música é escolhida no título, em "Música da festa". bpm = batidas por minuto dela,
  // para as luzes e a dança irem no ritmo (a batida padrão é 120).
  festa: { bpm: 120 },

  // CRÉDITOS: rolam quando um time chega ao altar. A música é escolhida no título,
  // em "Música dos créditos". Os times, os noivos e os magos entram sozinhos;
  // aqui vão as linhas extras: ['função', 'nome'].
  creditos: {
    linhas: [
      ['Ideia e direção', 'Nego'],
      ['Roteiros das aventuras', 'Os noivos'],
      ['Programação e desenhos', 'Claude'],
    ],
    final: 'Feito com muito amor para as nossas noivas ♥',
  },
};
