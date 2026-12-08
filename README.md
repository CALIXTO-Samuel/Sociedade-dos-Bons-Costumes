# A Sociedade dos Bons Costumes

Jogo narrativo e de simulação social em 3D, ambientado em Ashbourne, uma cidade fictícia inspirada na sociedade vitoriana do século XIX.

O projeto combina exploração livre em terceira pessoa, personagens não jogáveis com autonomia e memória, simulação social persistente e diálogos gerados por IA sob validação de regras determinísticas.

## Estado do projeto

**Fase:** fundação técnica e protótipo inicial.

### Decisões confirmadas
- Plataforma inicial: navegador de computador.
- Visual: 3D detalhado, câmera em terceira pessoa e exploração livre.
- Experiência individual na primeira versão.
- Salvamento automático e contínuo como requisito.
- Backend em Python/FastAPI.
- Frontend em React/TypeScript com tecnologia 3D para navegador.
- PostgreSQL gerenciado na nuvem como banco-alvo.
- Camada de IA independente de provedor, preparada para modelos locais e APIs.
- Duas formas de começar a vida profissional: escolher uma profissão na criação ou começar sem profissão e procurar oportunidades durante o jogo.

## Princípio central da simulação

A IA interpreta intenções, gera diálogos e narra acontecimentos. O motor determinístico do jogo valida permissões, tempo, dinheiro, competências, relações e consequências. A IA não altera diretamente o estado persistente nem inventa transações.

## Estrutura

- `frontend/`: aplicação web e experiência 3D.
- `backend/`: API, motor de simulação, personagens e adaptadores de IA.
- `database/`: migrações e dados iniciais.
- `docs/`: especificações do produto e arquitetura.
- `tests/`: testes automatizados.

## Desenvolvimento local

Os comandos e requisitos de execução serão documentados conforme a primeira implementação executável for consolidada. Nunca coloque chaves de API ou credenciais no repositório.

## Documentação

- [Especificação do produto](docs/PRODUCT_SPEC.md)
- [Arquitetura técnica](docs/ARCHITECTURE.md)
- [Plano do MVP](docs/MVP.md)

## Aviso

Ashbourne, seus habitantes e suas instituições são ficcionais. O projeto está em desenvolvimento; recursos descritos na documentação são objetivos de produto, não funcionalidades já concluídas.
