# Roadmap

## Etapa 0 — especificação e fundação
- [x] Consolidar visão, sistemas e princípios da IA.
- [x] Definir cronologia inicial: 1888.
- [x] Definir o primeiro recorte: praça central compacta e expansível.
- [x] Inicializar frontend Next.js, backend FastAPI e documentação.
- [x] Configurar GitHub Actions para lint, build, auditoria e testes.

## Etapa 1 — protótipo 3D
- [x] Escolher Three.js com React Three Fiber para o primeiro protótipo.
- [x] Cena de praça com construções, iluminação e moradores de teste.
- [x] Câmera em terceira pessoa e movimento WASD.
- [x] Criação inicial de personagem, origens e ocupações.
- [x] Interação contextual por proximidade e diálogo de teste.
- [x] Salvamento local automático.
- [ ] Colisões, navegação refinada e animações.
- [ ] Validar lint e build em CI após a atualização das dependências.

## Etapa 2 — motor de mundo e personagem
- [x] Calendário ficcional determinístico em 1888 no backend.
- [x] Endpoints iniciais para consultar e avançar o calendário.
- [ ] Criação de personagem validada no backend.
- [ ] PostgreSQL e persistência segura.
- [ ] Estado de mundo e progresso sincronizados com servidor.
- [ ] Primeiro distrito com interiores e pontos de interesse.
- [ ] NPCs com agenda, objetivos e dados persistentes.

## Etapa 3 — simulação social
- [ ] Diálogo livre com interpretação estruturada de intenção.
- [ ] Personalidades, memória limitada e relações.
- [ ] Profissões, competências e oportunidades integradas.
- [ ] Economia, transações e inventário validados pelo backend.
- [ ] Acesso a locais e consequências proporcionais.
- [ ] Eventos processados durante ausência.

## Etapa 4 — história e instituições
- [ ] Grande Biblioteca e catálogo histórico.
- [ ] Ferrovia com embarque e animação de retorno.
- [ ] Telégrafo e aprendizagem de decodificação.
- [ ] Gazeta de Ashbourne.
- [ ] Representação contextual de desigualdade e saúde pública.
- [ ] Catarina, Primeiro-Ministro e instituições com autonomia.

## Etapa 5 — economia, expansão e lançamento
- [ ] Economia completa e serviços.
- [ ] Mais distritos, interiores e instituições.
- [ ] Segurança, privacidade, desempenho e acessibilidade.
- [ ] PostgreSQL gerenciado, backups e observabilidade.
- [ ] Estratégia de IA com limites de custo, cache e provedores alternativos.
- [ ] Testes de aceitação e publicação.

## Aceite do MVP
Criar e salvar personagem; retornar com progresso; explorar em terceira pessoa; conversar com NPCs distintos; respeitar limites de memória; validar tempo, dinheiro, acesso e consequências no backend; pesquisar na Biblioteca sem perder a cena.
