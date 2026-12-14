# Plano do MVP

## Fase 0 — Fundação
- [x] Criar repositório e documentação inicial.
- [x] Aplicação web mínima em Next.js.
- [x] Primeira cena 3D com Three.js / React Three Fiber.
- [x] Criação inicial de personagem e três origens sociais.
- [x] Movimentação em terceira pessoa e interação contextual de teste.
- [x] Persistência autoritativa da personagem em SQLite local.
- [x] API de criação, recuperação e ações validadas.
- [x] Frontend conectado ao motor de personagens.
- [x] Pipeline de integração contínua configurado; última execução ainda em andamento.

## Fase 1 — Primeiro recorte jogável
- [x] Praça central em 3D com edifícios, iluminação e moradores de teste.
- [x] Controles WASD, corrida e câmera de acompanhamento.
- [x] Conversas contextuais de teste com moradores próximos.
- [x] Calendário inicial em 1888 e avanço de tempo por ações.
- [x] Diário simples de atividades.
- [x] Conversa e descanso avançam o tempo pelo motor do servidor.
- [ ] Colisões, navegação, animações e acessibilidade dos controles.
- [ ] Contas de usuário e sincronização multiusuário.

## Fase 2 — Sistemas de mundo
- [x] Motor determinístico inicial de criação de personagem e ações (conversa e descanso).
- [x] Validação no servidor e persistência SQLite local; dinheiro e atributos do cliente não são aceitos como fonte de verdade.
- [ ] Personagens não jogáveis com agenda, objetivos, relações e memória limitada.
- [ ] Eventos simulados durante ausência do jogador.
- [ ] Economia, inventário, propriedades, salários e serviços.
- [ ] Profissões, competências, aprendizagem e mudanças de carreira integradas ao mundo.
- [ ] Permissões, reputação, influência e consequências proporcionais.
- [ ] Saúde e condições históricas com tratamento contextual e não gráfico.

## Fase 3 — Narrativa e conhecimento
- [ ] Adaptadores de IA independentes de provedor.
- [ ] Diálogo livre em português, com fatos e estado validados pelo backend.
- [ ] Grande Biblioteca pesquisável e conteúdo historicamente datado.
- [ ] Gazeta de Ashbourne alimentada apenas por acontecimentos reais do mundo.
- [ ] Ferrovia, estação, viagem curta e telégrafo funcional.
- [ ] Catarina, Primeiro-Ministro e instituições com rotinas e relações próprias.

## Fase 4 — Expansão e lançamento
- [ ] Ampliar bairros e interiores com carregamento eficiente.
- [ ] Áudio, animações, efeitos ambientais e direção de arte final.
- [ ] PostgreSQL gerenciado, autenticação, backups e observabilidade.
- [ ] Segurança, privacidade, limites de uso e proteção contra abuso.
- [ ] Testes de desempenho em computadores modestos.
- [ ] Testes de aceitação, acessibilidade e revisão histórica.

## Critérios mínimos de validação
- A pessoa cria uma personagem e retorna com o progresso salvo.
- A personagem se movimenta em terceira pessoa e interage com moradores.
- O tempo avança por ações validadas.
- NPCs têm identidades e informações distintas, limitadas ao que sabem.
- A IA não altera diretamente dinheiro, inventário ou estado persistente.
- A personagem consegue iniciar uma carreira ou procurar uma ocupação durante o jogo.
- O jogo funciona em navegador desktop sem depender de serviços pagos para a cena básica.
