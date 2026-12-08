# A Sociedade dos Bons Costumes

Jogo narrativo e simulador social 3D ambientado em Ashbourne, cidade fictícia inspirada na era vitoriana.

**Estado:** fundação e protótipo inicial em desenvolvimento. A documentação descreve objetivos de produto; não significa que todos os sistemas já estejam implementados ou jogáveis.

## Conceito
Exploração livre em terceira pessoa, NPCs autônomos, simulação social persistente, profissões, economia, história alternativa e uma Grande Biblioteca. A IA interpreta intenções e produz diálogos; o motor determinístico valida regras e altera o estado do mundo.

## Documentação do projeto
- [Visão do produto](docs/PRODUTO.md)
- [Ambientação histórica](docs/AMBIENTACAO-HISTORICA.md)
- [Sistemas de jogo](docs/SISTEMAS.md)
- [Personagens centrais](docs/PERSONAGENS.md)
- [Grande Biblioteca](docs/BIBLIOTECA.md)
- [Arquitetura técnica](docs/ARQUITETURA.md)
- [Roadmap](docs/ROADMAP.md)
- [Decisões e pendências](docs/DECISOES.md)
- [Modelo de dados inicial](docs/MODELO-DE-DADOS.md)

## Stack candidata
- Frontend: Next.js, React e TypeScript.
- 3D: comparar Three.js + React Three Fiber e Babylon.js em protótipo.
- Backend: Python e FastAPI.
- Banco: PostgreSQL gerenciado.
- IA: adaptadores para modelos locais e APIs externas.

## Princípio técnico central
A IA interpreta intenções, gera diálogos e narra acontecimentos. O motor determinístico valida permissões, tempo, economia, saúde, competências, relações e consequências. A IA não altera diretamente o banco de dados nem inventa transações ou mudanças de estado.

## Desenvolvimento
Começar por uma área 3D pequena e funcional, validar desempenho e construir os sistemas em etapas. O tamanho do primeiro mapa, a cronologia exata e alguns detalhes de design ainda estão pendentes.

## Segurança
Nunca versionar chaves de API, senhas ou credenciais. Dados de personagens fictícios não devem exigir informações pessoais reais.

## Licença
Ainda não definida.
