# Diagramas de Sequência — Prumo

<!--
Um diagrama por caso de uso relevante (fluxo principal + exceções importantes).
Título de cada seção: "## Sequência — UC-001 Criar e especificar um projeto novo (gerar documentos)

```mermaid
sequenceDiagram
    autonumber
    actor U as Freelancer
    participant G as Interface (gui/index.html)
    participant S as Servidor (servidor.py)
    participant C as CLI (cli.py)
    participant F as Formulário (formulario.py)
    participant D as Geração (geracao.py)
    U->>G: Edita um passo do formulário
    G->>S: POST com X-Prumo-Token
    S->>S: Confere token, comando permitido e tamanho
    S->>C: prumo --json formulario salvar
    C->>F: Valida e atribui IDs
    alt estrutura válida
        F-->>G: IDs criados
    else ID repetido ou tipo errado
        F-->>G: Erro com o campo
    end
    U->>G: Gerar documentos
    G->>S: prumo --json gerar --simular
    S->>C: gerar --simular
    C->>D: Compara cada bloco com o hash
    D-->>G: Prévia por bloco
    U->>G: Confirma
    G->>S: prumo --json gerar
    S->>C: gerar
    C->>D: Reescreve blocos intocados e acrescenta itens novos nos editados
    D-->>G: Documentos gravados
```

- A interface nunca grava arquivos sozinha: tudo passa pela CLI com `--json` (`prumo_cli/servidor.py`, lista `PERMITIDOS`).
- `prumo gerar` é idempotente: rodar de novo sem mudar o formulário não altera nada (RN-004).
- Documento aprovado não é tocado (RN-001).
