# ADR-004 — Hooks copiados para cada projeto

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

Os hooks rodam na máquina de quem abre o projeto, que pode não ter o Prumo instalado.

## Decisão

Os hooks são scripts Python só com a biblioteca padrão, copiados para `.claude/hooks/` de cada projeto.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Hooks chamando o Prumo instalado | Uma cópia só | Projeto quebra sem o Prumo |

## Consequências

- **Positivas:** O projeto é autossuficiente
- **Negativas / riscos:** Atualizar hooks exige `prumo agentes` em cada projeto
- **Documentos afetados:** RF-015, RF-018, RF-019
