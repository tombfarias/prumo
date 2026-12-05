# ADR-005 — settings.json gerado por código

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

Os hooks podem rodar pelo Python ou pelo `prumo.exe`, e o `settings.json` muda conforme o caso.

## Decisão

O `settings.json` é montado por código a partir de marcadores `HOOK:<nome>` no modelo.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Dois modelos de settings.json | Simples de ler | Duplicação que diverge |

## Consequências

- **Positivas:** Troca Python ↔ `prumo.exe` sem duplicar o modelo
- **Negativas / riscos:** O modelo sozinho não mostra o comando final
- **Documentos afetados:** RF-015
