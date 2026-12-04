# ADR-002 — Modelos como arquivos editáveis

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

Perfis, modelos e catálogos mudam mais do que o código e devem ser editáveis por quem não programa.

## Decisão

Tudo o que vai para um projeto fica em `templates/` como arquivo (Markdown e JSON). A chave entre chaves duplas é o único mecanismo de modelo.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Modelos dentro do código Python | Um arquivo só | Editar texto exige mexer em código |

## Consequências

- **Positivas:** Perfil, modelo ou opção nova sem tocar em `prumo_cli/`
- **Negativas / riscos:** Os testes precisam garantir que nenhum marcador fica sem valor
- **Documentos afetados:** RNF-009
