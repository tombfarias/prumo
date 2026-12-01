# ADR-003 — Especificação em Markdown com IDs

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

A especificação precisa ser lida pelo cliente, versionada no git e cruzada pelo Prumo.

## Decisão

Documentos em Markdown; cada item tem um ID (RF-001, UC-001...) definido uma vez e citado nos demais (RN-002). Nenhum banco de dados.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Banco de dados ou JSON como fonte | Consulta fácil | Ilegível para o cliente; diffs ruins |

## Consequências

- **Positivas:** Legível, versionável e rastreável por `prumo rastreabilidade`
- **Negativas / riscos:** O parser de IDs depende de convenções de escrita
- **Documentos afetados:** RF-012, RF-013
