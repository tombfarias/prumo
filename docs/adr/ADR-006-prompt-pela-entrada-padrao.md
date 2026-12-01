# ADR-006 — Prompt pela entrada padrão

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

No Windows, aspas e caracteres especiais quebram argumentos longos de linha de comando.

## Decisão

O Prumo envia o prompt ao `claude -p` pela entrada padrão, nunca como argumento.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Prompt como argumento | Um passo a menos | Quebra com aspas e acentos no Windows |

## Consequências

- **Positivas:** Prompts de qualquer tamanho e conteúdo
- **Negativas / riscos:** Nenhuma relevante
- **Documentos afetados:** RF-017
