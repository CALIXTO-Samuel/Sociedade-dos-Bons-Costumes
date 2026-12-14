# Modelo de dados inicial

Esboço para orientar o desenho relacional; será revisto durante a implementação.

## Entidades
- users: conta e autenticação.
- player_characters: personagem, origem, aparência e atributos.
- world_states: configuração e estado persistente.
- locations: distritos, edifícios, interiores e permissões.
- characters: NPCs e personagens.
- npc_schedules: agenda e compromissos.
- relationships: relações direcionais.
- memories: fatos que cada NPC presenciou ou aprendeu.
- events: eventos narrativos e simulação.
- decisions: ações propostas, validadas, aceitas ou rejeitadas.
- calendar_events: calendário e eventos programados.
- professions, skills, character_skills: carreiras e competências.
- inventory, items: objetos e posses.
- economy_transactions: transações auditáveis.
- health_states, disease_exposures: saúde e riscos.
- letters, telegrams: correspondência e telegramas.
- newspaper_articles: Gazeta.
- dictionary_entries, word_variations, expressions, synonyms: Biblioteca.
- historical_sources, library_works: fontes e catálogo.
- user_saved_words, vocabulary_history: dados da Biblioteca.

## Persistência do protótipo\n- SQLite local armazena o estado completo da personagem entre sessões do servidor.\n- O navegador armazena o identificador e recupera o estado pela API.\n- A API não aceita dinheiro, reputação, energia ou competências enviados pelo cliente como estado autoritativo.\n- Esta implementação é apenas para desenvolvimento local; não publicar sem autenticação, isolamento por proprietário e migração para PostgreSQL.\n\n## Integridade
- Mutação relevante registra origem, horário do mundo e ator.
- Saldos são derivados de transações; IA não altera saldos diretamente.
- Memórias guardam fonte e escopo de conhecimento.
- Eventos têm estado e resultado para evitar duplicação durante processamento de ausência.
- Dados de um usuário não podem ser acessados por outro.
- Conteúdo histórico guarda referência e data de disponibilidade.
