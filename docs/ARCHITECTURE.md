# Arquitetura técnica

## Direção inicial
Monólito modular com separação clara entre apresentação, API, regras de simulação, persistência e provedores de IA. Evitar microserviços antes de existir necessidade comprovada.

## Componentes
- Frontend: Next.js, React e TypeScript.
- Renderização 3D: Three.js via React Three Fiber; avaliar desempenho em navegadores e computadores modestos.
- Backend: Python e FastAPI.
- Persistência: PostgreSQL gerenciado.
- IA: adaptadores independentes de provedor, com suporte futuro a modelos locais e APIs externas.
- Testes: testes unitários do motor e testes de integração da API.

## Limites de responsabilidade
1. Frontend apresenta o mundo, recebe controles e envia intenções.
2. API autentica, valida payloads e coordena os serviços.
3. Motor determinístico verifica regras, permissões, tempo, dinheiro, competências, relações e consequências.
4. Camada de IA recebe contexto permitido e retorna propostas estruturadas de diálogo, narração ou intenção interpretada.
5. Persistência registra somente alterações aprovadas pelo motor.

A IA não recebe credenciais do banco e não executa SQL. Toda alteração persistente passa por serviços de domínio com validação.

## Módulos de backend
- `characters`: criação, origem, atributos e estado da personagem.
- `professions`: catálogo de profissões, competências, requisitos, vagas e progressão.
- `simulation`: relógio do mundo, ações e regras.
- `relationships`: relações entre personagens e histórico de interações.
- `economy`: saldos, salários, preços e transações.
- `events`: eventos locais e processamento de acontecimentos durante ausência.
- `calendar`: dias, meses, estações e agendas.
- `ai`: adaptadores, diálogo, narração e memória contextual.
- `library`: verbetes, expressões, busca e referências.
- `api`: endpoints HTTP.

## Dados
O PostgreSQL será a fonte persistente de verdade. Tabelas futuras incluem usuários, personagens, estado do mundo, locais, NPCs, relações, memórias, profissões, competências, vagas, eventos, transações, inventário, calendário e verbetes.

## Segurança
- Segredos apenas em variáveis de ambiente no servidor.
- Senhas com hash apropriado quando autenticação for implementada.
- Isolamento de dados por usuário.
- Validação de entrada, rate limiting e proteção contra prompt injection.
- Logs sem dados pessoais desnecessários.
- Backups e migrações versionadas.

## Decisões ainda pendentes
- Comparar React Three Fiber e Babylon.js por meio de protótipo.
- Selecionar hospedagem da API e PostgreSQL.
- Escolher estratégia de autenticação.
- Selecionar provedores de IA com base em custo, privacidade e qualidade.
- Definir tamanho e conteúdo da primeira área jogável.
