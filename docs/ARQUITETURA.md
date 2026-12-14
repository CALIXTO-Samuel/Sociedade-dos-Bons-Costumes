# Arquitetura técnica

## Direção
Monólito modular inicialmente. Separar domínios sem introduzir microserviços antes de necessidade comprovada.

## Stack candidata
- Frontend: Next.js, React e TypeScript.
- 3D inicial: Three.js com React Three Fiber; validar desempenho antes de consolidar a escolha para a cidade completa.
- Backend: Python + FastAPI.
- Banco: PostgreSQL gerenciado.
- Redis opcional em etapa posterior.
- IA: adaptadores para modelos locais e APIs externas.

## Responsabilidades
**Frontend:** renderização 3D, câmera, controles, interface, diálogos, inventário e comunicação com API. Não é autoridade sobre dinheiro, permissões ou estado definitivo.

**Backend/motor:** autoridade sobre calendário, tempo, locais, permissões, economia, saúde, profissões, relações, eventos, memória e persistência.

**IA:** interpreta intenção e produz proposta estruturada ou resposta narrativa. Não recebe credenciais de banco nem acesso direto a mutações.

## Fluxo de ação
1. Usuário descreve intenção.
2. IA classifica e propõe ação estruturada.
3. Backend valida identidade, localização, tempo, requisitos, permissões e estado.
4. Motor executa ou rejeita.
5. Resultado é persistido.
6. IA narra somente o resultado validado.

## Estrutura sugerida
```text
frontend/
  app/ components/ game/ hooks/ lib/ public/
backend/
  app/
    api/
    engine/
      calendar/ characters/ economy/ events/ health/
      locations/ professions/ relationships/ simulation/
    ai/
      adapters/ dialogue/ narrator/ memory/
    library/ models/ services/
database/
  migrations/ seeds/
docs/
tests/
```

## Segurança
Autenticação, hash de senha, isolamento por usuário, chaves apenas no servidor, validação de entrada, proteção contra prompt injection, limites de uso, logs de auditoria e backups. Não coletar dados pessoais reais para personagens fictícios.

## Desempenho e implantação
Mapa inicial definido como uma praça central compacta e expansível. A experiência inicial já usa uma cena 3D e controles em terceira pessoa. Otimizar modelos, texturas, iluminação, draw calls e carregamento. Frontend e API podem ser implantados separadamente; provedor e credenciais ainda não definidos. Segredos nunca entram no Git.
