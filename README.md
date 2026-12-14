# A Sociedade dos Bons Costumes

Jogo narrativo e simulador social 3D ambientado em Ashbourne, cidade fictícia inspirada na era vitoriana. A primeira versão de desenvolvimento está situada em **1888**.

**Estado:** protótipo 3D inicial publicado. A praça, criação de personagem, movimentação, diálogos de teste e salvamento local já existem. Os sistemas completos de simulação, IA, economia e persistência em nuvem ainda estão em desenvolvimento.

## Experimentar localmente

### Frontend
```bash
cd frontend
npm install
npm run dev
```

Abra `http://localhost:3000`. A experiência jogável fica em `/game`.

Controles: WASD para mover, Shift para correr e E para conversar com um morador próximo. O navegador guarda o identificador da personagem; o estado autoritativo fica no SQLite do backend. Execute frontend e backend ao mesmo tempo.

### Backend
```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

A API fica em `http://127.0.0.1:8000`; a documentação interativa está em `/docs`. O calendário, a criação de personagens e as ações iniciais são validados pelo backend. O estado das personagens é salvo em SQLite local (`backend/app/data/ashbourne.sqlite3` por padrão). Para alterar o local do banco, defina `ASHBOURNE_DB_PATH` antes de iniciar a API. O frontend consulta o estado no servidor e não pode definir diretamente dinheiro, energia ou reputação.

Para executar os testes:
```bash
cd backend
PYTHONPATH=. pytest -q
```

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

## Stack inicial
- Frontend: Next.js, React e TypeScript.
- 3D: Three.js com React Three Fiber.
- Backend: Python e FastAPI.
- Persistência: armazenamento local no protótipo; PostgreSQL gerenciado será introduzido para contas e progresso em nuvem.
- IA: arquitetura futura com adaptadores para modelos locais e APIs externas.

## Princípio técnico central
A IA interpreta intenções, gera diálogos e narra acontecimentos. O motor determinístico valida permissões, tempo, economia, saúde, competências, relações e consequências. A IA não altera diretamente o banco de dados nem inventa transações ou mudanças de estado.

## Qualidade
O GitHub Actions executa lint e build do frontend, auditoria de dependências e testes automatizados do backend em cada atualização da branch principal.

## Segurança
Nunca versionar chaves de API, senhas ou credenciais. Dados de personagens fictícios não devem exigir informações pessoais reais.

## Licença
Ainda não definida.
