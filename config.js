// =====================================================================
//  CONFIGURAÇÃO DO JOGO — tudo que dá pra personalizar está aqui.
//  Mude só o que está entre aspas ou os números. Salve e recarregue.
// =====================================================================
window.CONFIG = {
  titulo: 'O Labirinto das Esposas',
  nomeDaNoiva: 'Esposa', // nome que aparece na versão de celular (uma esposa só)

  times: [
    { nome: 'Time Rosa', cor: '#ff6f9c' }, // lado esquerdo da tela
    { nome: 'Time Lilás', cor: '#a98bff' }, // lado direito da tela
  ],

  // ---------------------------------------------------------------------
  //  MARIDOS — cada um fica parado no caminho do labirinto, na ordem abaixo.
  //  Quando a esposa chega perto, começa a AVENTURA dele. No fim, o time ganha
  //  o PRÊMIO e o marido passa a seguir a esposa.
  //
  //  boneco:  'eu' = boneco personalizado; 'ogro' = o Shrek; ou 1 a 6 = bonecos prontos.
  //  foto:    caminho de uma imagem (ex.: 'fotos/rafael.jpg'). Se tiver, aparece no lugar do retrato.
  //  premio:  'tocha' (enxerga mais longe), 'picareta' (quebra pedras),
  //           'bussola' (seta para o próximo objetivo) ou qualquer texto,
  //           que vira um prêmio "da vida real" (ex.: 'Um shot de tequila!').
  //  aventura: lista de passos, na ordem:
  //     'texto'                                  -> o marido fala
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
      nome: 'Bruno', boneco: 'bruno', foto: '', premio: 'tocha', premioReal: 'Uma dança com o Bruno!',
      // desculpas que ele usa como "ataque" na luta (se não tiver, usa a lista geral lá embaixo)
      desculpas: ['Eu esqueci!', 'Comecei outra coisa...', 'É o TDAH!', 'Já ia lavar!'],
      aventura: [
        { narrador: 'Praia do Rosa, dezembro de 2018. Na festa, um cara de camisa azul vem cambaleando até a equipe.' },
        'Oi, eu sou o Bruno! Minha dança é nível 1, mas a chegaceira é nível 9. Bora dançar?',
        { pergunta: 'A Nick recusou a dança. O que o Bruno fez em seguida?', opcoes: ['Foi embora triste', 'Pediu o número dela', 'Dançou sozinho', 'Fingiu um desmaio'], certa: 2,
          acertou: 'Dança nível 1, chegaceira nível 9. Funcionou!', errou: 'Que nada! Eu não desisto fácil assim. Tenta de novo.' },
        { narrador: 'Toda sexta-feira o celular apita. É o Bruno: "Vai fazer alguma coisa hoje?"' },
        { pergunta: 'Mais uma sexta, mais uma mensagem do Bruno. Aceitar o convite?', certa: 1,
          acertou: 'Finalmente! Foram só 3 meses de mensagens.', errou: 'Tudo bem, sexta que vem eu pergunto de novo. Vai fazer algo hoje?' },
        { pergunta: 'Onde foi o primeiro beijo do Bruno e da Nick?', opcoes: ['Na Praia do Rosa', 'Numa pracinha em Floripa', 'Num barco na Indonésia', 'Na cozinha de casa'], certa: 2,
          acertou: 'Isso! Do lado do escorregador, no meio dos universitários.', errou: 'Errou! Dica: tinha escorregador e universitário bebendo na rua.' },
        { pergunta: 'Quem recebe as visitas lá em casa tentando morder?', opcoes: ['O Bruno', 'A Nick', 'O Dino', 'O vizinho'], certa: 3,
          acertou: 'O Dino! Bravo, mas é o nosso cachorrinho.', errou: 'Eu não mordo ninguém! Tenta de novo.' },
        { pergunta: 'O Bruno lavou a louça antes de vir pra esta festa?', certa: 2,
          acertou: 'Como vocês sabem? Comecei outra coisa e esqueci...', errou: 'Quem dera! Eu esqueci. Tenta de novo.' },
        { narrador: 'A Nick viu a pia cheia de louça. O Bruno já vem com as desculpas prontas!' },
        { luta: true },
        'Vocês venceram! O prêmio é uma dança comigo. Nível 1, mas com muito amor!',
      ],
    },
    {
      nome: 'Shrek', boneco: 'ogro', foto: '', premio: 'picareta',
      aventura: [
        { narrador: 'Um marido verde e enorme está sentado na lama, comendo uma cebola.' },
        'Ei! O que vocês estão fazendo no MEU pântano?!',
        { pergunta: 'Vocês vieram buscar o marido mais cheiroso da festa?', certa: 1, acertou: 'Cheiroso?! Ninguém nunca me disse isso...', errou: 'Então podem voltar por onde vieram!' },
        { pergunta: 'Ogros são cheios de camadas, que nem...', opcoes: ['Uma cebola', 'Um bolo de casamento', 'Um pavê', 'Um véu'], certa: 1, acertou: 'Isso! Camadas! Vocês entendem de ogro.', errou: 'Não, não... pensa em algo que faz chorar.' },
        { pergunta: 'Ele pode levar o burro falante pra morar com vocês?', certa: 2, acertou: 'Tá bom... ele ia falar o dia inteiro mesmo.', errou: 'Sério?! Ele não ia calar a boca nunca. Tenta de novo!' },
        'Tá bom, vocês venceram. Levem essa PICARETA: tem uma pedra enorme no caminho.',
      ],
    },
    {
      nome: 'Marido 4', foto: '', premio: 'Um brinde com as madrinhas!',
      aventura: [
        'Parou! Ninguém passa sem responder a pergunta final.',
        { pergunta: 'Você casaria comigo de novo?', certa: 1, acertou: 'SIM! A saída está logo ali!', errou: 'Como assim NÃO?! Pensa de novo...' },
        'Bora pra saída! Mas antes, um prêmio pra comemorar.',
      ],
    },
  ],

  // ---------------------------------------------------------------------
  //  FRASES DA ESPOSA — apertando o botão X do controle (ou Y), a esposa solta
  //  uma dessas frases num balão, sorteada. Pode pôr quantas quiser.
  //  Teclado: E (time da esquerda) e O (time da direita). Celular: botão 💬.
  // ---------------------------------------------------------------------
  frasesDaNoiva: [
    'Bruno, se eu for na cozinha e a louça não tiver lavada, tu vai panhar!',
    'Bruno, não deu descarga!',
    'Bruno, esqueceu a louça!',
    'Vamos pra praia!',
    'Amor, abre um vinho pra mim!',
    'Sai do Claude!',
  ],

  // Desculpas que os maridos usam como "ataque" nas lutas.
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
    noivosParaSair: 'todos', // quantos maridos precisam seguir a esposa para a saída abrir ('todos' ou um número)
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
    falar: [2, 3], // botões X e Y: a esposa fala uma frase
    festa: [4, 5], // gatilhos L1 e R1: modo festa (globo de discoteca)
  },

  // MODO FESTA (L1 ou R1 no controle, P no teclado, 🪩 no celular)
  // musica = arquivo em assets/ que toca na festa ('' = batida padrão). No título, o botão
  // "Festa" troca por outro arquivo só naquele navegador. bpm = batidas por minuto da música,
  // para as luzes e a dança irem no ritmo (MC Poze nos anos 80 ≈ 128; a batida padrão é 120).
  festa: { musica: 'musica_festa_poze.mp3', nome: 'MC Poze anos 80', bpm: 128 },

  // CRÉDITOS: rolam quando um time escapa do templo. musica = arquivo em assets/
  // ('' = música do título); o botão "Créditos" do título troca por outro arquivo.
  // Os times, os maridos e os magos entram sozinhos; aqui vão as linhas extras: ['função', 'nome'].
  creditos: {
    musica: 'musica_creditos_predador.mp3',
    nome: 'Predador (1982)',
    linhas: [
      ['Ideia e direção', 'Nego'],
      ['Roteiros das aventuras', 'Os maridos'],
      ['Programação e desenhos', 'Claude'],
    ],
    final: 'Feito com muito amor para as nossas esposas ♥',
  },
};
