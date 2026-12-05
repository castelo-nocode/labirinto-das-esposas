// VAGA 5 — ainda vazia. Quem ficar com ela: troque "ativo: false" por "ativo: true",
// mude o nome do arquivo se quiser (ex.: 05-rafael.js, e o caminho nos dois index*.html),
// e escreva a jornada. Como escrever: veja maridos/LEIAME.md. Para testar só esta jornada:
//   index.html?testar=Marido 5
marido({
  ativo: false, // enquanto for false, este marido não aparece no jogo
  nome: 'Marido 5', time: 1, boneco: 3, foto: '', premio: 'tocha',
  aventura: [
    { narrador: 'Conte aqui onde e como a esposa encontra o marido.' },
    'Oi, amor! Antes de eu te seguir, responde uma coisa...',
    { pergunta: 'Pergunta de SIM ou NÃO?', certa: 1, acertou: 'Isso!', errou: 'Errou! Tenta de novo.' },
    { pergunta: 'Pergunta de alternativas?', opcoes: ['A', 'B', 'C', 'D'], certa: 2 },
    'Bora! Agora eu te sigo.',
  ],
  // obstáculo opcional: apague as barras // das linhas abaixo para usar
  // obstaculo: {
  //   imagem: 'louca', // 'louca' ou 'toalha' (ou um desenho novo em assets/)
  //   bloqueado: ['O que aparece quando o time chega sem o marido.'],
  //   resolve: ['O que o marido fala quando resolve.', { narrador: 'O que acontece.' }],
  // },
});
