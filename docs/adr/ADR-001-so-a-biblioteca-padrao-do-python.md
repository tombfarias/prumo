# ADR-001 — Só a biblioteca padrão do Python

| Campo | Valor |
|---|---|
| Status | Aceita |
| Data | 01/12/2026 |
| Decisores | tombfarias |

## Contexto

Instalar o Prumo não pode exigir `pip` nem internet, e o executável do Windows precisa empacotar tudo.

## Decisão

O Prumo usa só a biblioteca padrão do Python 3.9+. A interface é HTML/CSS/JS puro, com o Mermaid embutido.

## Alternativas consideradas

| Alternativa | Prós | Contras |
|---|---|---|
| Frameworks (Click, Jinja, FastAPI) | Menos código | Instalação e executável mais frágeis; quebra offline |

## Consequências

- **Positivas:** Instala com `git clone` e roda offline; o executável é pequeno
- **Negativas / riscos:** Código próprio para modelos, HTTP e argumentos
- **Documentos afetados:** RNF-001, RNF-003
