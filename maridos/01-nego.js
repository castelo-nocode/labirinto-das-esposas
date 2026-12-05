// JORNADA DO NEGO — só o Nego edita este arquivo (assim ninguém briga no merge).
// Como escrever: veja maridos/LEIAME.md. Para testar só esta jornada:
//   index.html?testar=Nego

marido({
  nome: 'Nego', time: 1, boneco: 'eu', foto: '', premio: 'tocha',
  aventura: [
    'Amor?! Que bom que você chegou! Eu me perdi nessa caverna escura...',
    'Mas antes de eu te seguir, preciso saber umas coisas.',
    { pergunta: 'Você me ama mesmo de pijama velho?', certa: 1, acertou: 'Ufa! Então tá tudo certo.', errou: 'Hmm... vou fingir que não ouvi. Pensa melhor!' },
    { pergunta: 'Qual é o meu prato preferido?', opcoes: ['Lasanha', 'Churrasco', 'Sushi', 'Miojo'], certa: 2 },
    'Pega essa TOCHA, eu achei no chão. Agora me leva daqui!',
  ],
  // obstáculo: fica no caminho e só sai com este marido junto (veja maridos/LEIAME.md)
  obstaculo: {
    imagem: 'toalha',
    bloqueado: ['Uma TOALHA DE BANHO MOLHADA largada no chão, no meio do caminho!', 'Essa toalha é da Isadora... mas quem usou não foi ela.'],
    resolve: [
      'Ops... ela tava ali pendurada, achei que era a minha.',
      { narrador: 'O Nego estende a toalha da Isadora no varal e jura usar só a dele.' },
      'Prometo: nunca mais uso a tua toalha, amor. Pode passar!',
    ],
  },
});
