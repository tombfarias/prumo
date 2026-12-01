# ADR-007 — Interface por cima do --json

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

A interface não pode ter regras próprias que a CLI não tenha.

## Decisão

Toda ação da interface passa por `prumo --json <comando>`, chamado pelo servidor local (lista `PERMITIDOS`). O servidor só lê e grava documentos (com proteção dos aprovados) e serve os arquivos estáticos.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Servidor chamando funções Python direto | Menos processos | Regras duplicadas; a CLI fica para trás |

## Consequências

- **Positivas:** Tudo o que a interface faz também roda por script
- **Negativas / riscos:** Um processo por chamada
- **Documentos afetados:** RF-024, RN-007
