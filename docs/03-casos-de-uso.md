# Casos de Uso — Prumo

| Campo | Valor |
|---|---|
| Versão | 0.1 |
| Data | 01/12/2026 |
| Status | Rascunho |

<!--
Cada caso de uso tem um ID UC-001, UC-002... no título (### UC-001 — Nome).
Dentro do bloco do caso de uso, cite os requisitos (RF/RNF), regras (RN) e telas (TL)
que ele atende: é isso que alimenta a matriz de rastreabilidade (`prumo rastreabilidade`).
Use verbos no infinitivo para o nome: "Cadastrar cliente", "Emitir relatório".
-->

## 1. Atores

<!-- prumo:gerado:atores h=031a8ca4 -->
| Ator | Tipo | Descrição |
|---|---|---|
| Freelancer | Primário | Usa o Prumo pela CLI, pela interface ou pelo PowerShell |
| Cliente | Secundário | Cliente do freelancer; aprova a especificação |
| Claude Code | Secundário (sistema) | Agente que completa documentos e implementa, guiado pelo kit |
| Figma | Secundário (sistema) | API REST e servidor MCP; opcional |
| GitHub Actions | Secundário (sistema) | Roda os testes e gera os executáveis a cada push na main |
<!-- prumo:gerado:fim -->

## 2. Diagrama de casos de uso

<!-- O Mermaid não tem diagrama de casos de uso nativo; usamos um flowchart com atores à
esquerda e casos de uso (elipses) dentro do limite do sistema. -->

<!-- prumo:gerado:diagrama h=2e94ab1a -->
```mermaid
flowchart LR
    a1(["Freelancer"])
    subgraph sistema["Prumo"]
        uc1(("UC-001 Criar e especificar um projeto novo"))
        uc2(("UC-002 Mapear um projeto existente"))
        uc3(("UC-003 Aprovar a especificação e controlar mudanças"))
        uc4(("UC-004 Implementar uma história com o Claude"))
        uc5(("UC-005 Orçar e acompanhar horas"))
        uc6(("UC-006 Instalar e abrir o Prumo"))
    end
    a1 --- uc1
    a1 --- uc2
    a1 --- uc3
    a1 --- uc4
    a1 --- uc5
    a1 --- uc6
```
<!-- prumo:gerado:fim -->

## 3. Especificações

<!-- prumo:gerado:especificacoes h=fcb7a25e -->
### UC-001 — Criar e especificar um projeto novo

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | Claude Code |
| Requisitos atendidos | RF-001, RF-004, RF-005, RF-006, RF-007, RF-008, RF-009, RF-014, RF-028, RF-029, RF-030, RF-031 |
| Regras de negócio | RN-003, RN-004, RN-002 |
| Telas | — |
| Pré-condições | Prumo instalado |
| Pós-condições | Pasta com `docs/`, kit em `.claude/`, `projeto.prumo.json`, `especificacao.prumo.json` e commit inicial; `prumo validar` sem erros |
| Gatilho | Projeto novo de um cliente |

#### Fluxo principal

1. O ator informa nome, cliente, pasta e perfil (`prumo novo` ou **Novo projeto**).
2. O sistema cria os documentos do perfil, o kit do Claude e o repositório git (`prumo_cli/projeto.py`).
3. O ator responde a entrevista guiada e completa o formulário (`prumo_cli/entrevista.py`, `prumo_cli/formulario.py`).
4. O sistema grava `especificacao.prumo.json` e atribui os IDs (RN-003).
5. O ator pede **Gerar documentos**; o sistema mostra a prévia e grava os blocos `prumo:gerado` (`prumo_cli/geracao.py`).
6. O ator roda `/especificar-projeto` no Claude Code, que completa só as lacunas.
7. O sistema valida lacunas, Mermaid, IDs e estilo (`prumo validar`).

#### Fluxos alternativos

- **FA-01 (passo 1):** stack fora dos perfis (`--stack`): o sistema ajusta comandos e convenções pelo `templates/catalogos/ferramentas.json`.
- **FA-02 (passo 5):** bloco já editado: o sistema só acrescenta os itens novos (RN-004).

#### Fluxos de exceção

- **FE-01:** pasta existente e não vazia: o sistema recusa e sugere `--forcar`.
- **FE-02:** formulário com ID repetido ou tipo errado: o sistema não grava e aponta o campo.

### UC-002 — Mapear um projeto existente

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | Claude Code |
| Requisitos atendidos | RF-002, RF-003, RF-009 |
| Regras de negócio | RN-005, RN-002 |
| Telas | — |
| Pré-condições | Pasta com código de um sistema que já existe |
| Pós-condições | `docs/00-mapa-do-codigo.md`, `projeto.prumo.json` com os comandos detectados e o kit instalado, sem sobrescrever nada (RN-005) |
| Gatilho | O freelancer assume ou continua um projeto existente |

#### Fluxo principal

1. O ator escolhe a pasta e roda `prumo mapear --simular` (ou **Analisar**).
2. O sistema lê os arquivos sem executá-los e mostra linguagens, stack, comandos e pastas de código (`prumo_cli/mapear.py`).
3. O ator ajusta perfil, stack ou comandos e confirma.
4. O sistema grava o mapa, cria só os documentos que faltam e mescla `CLAUDE.md`, `AGENTS.md`, `.gitignore` e `settings.json`.
5. O ator roda `/mapear-projeto-existente`; o Claude descreve o sistema em `docs/`, citando o arquivo de origem.

#### Fluxos alternativos

- **FA-01 (passo 1):** projeto já mapeado: o sistema só refaz o mapa e preenche comandos vazios (`--atualizar`).
- **FA-02 (passo 4):** documentação própria em `docs/`: o sistema a registra em `docs_ignorar`, fora da validação.

#### Fluxos de exceção

- **FE-01:** pasta inexistente: o sistema encerra com "Pasta não encontrada".

### UC-003 — Aprovar a especificação e controlar mudanças

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | Cliente |
| Requisitos atendidos | RF-010, RF-011, RF-012 |
| Regras de negócio | RN-001 |
| Telas | — |
| Pré-condições | Documento sem lacunas |
| Pós-condições | Documento registrado em `projeto.prumo.json` → `aprovados`, com o hash; os hooks bloqueiam a edição (RN-001) |
| Gatilho | O cliente aprova a especificação |

#### Fluxo principal

1. O ator roda `prumo aprovar docs/02-requisitos.md` (ou **Aprovar** na aba Documentos).
2. O sistema confere as lacunas e grava data e hash (`prumo_cli/projeto.py`).
3. O cliente pede uma mudança; o ator roda `prumo mudanca "título"`.
4. O sistema cria `docs/mudancas/CM-xxx.md`; o Claude analisa o impacto (skill `controle-de-mudancas`).
5. O ator libera o documento (`prumo desaprovar`), aplica a mudança e aprova de novo.

#### Fluxos alternativos

- **FA-01 (passo 2):** documento com lacunas: o sistema recusa; `--forcar` aprova mesmo assim.

#### Fluxos de exceção

- **FE-01:** documento aprovado alterado fora do Prumo: `prumo validar` acusa o hash diferente.

### UC-004 — Implementar uma história com o Claude

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | Claude Code |
| Requisitos atendidos | RF-013, RF-015, RF-016, RF-017, RF-018, RF-019, RF-022, RF-023 |
| Regras de negócio | RN-001, RN-006 |
| Telas | — |
| Pré-condições | História no backlog e documentos dela aprovados |
| Pós-condições | Código com os IDs nos comentários, testes passando, documentação revisada e execução no histórico |
| Gatilho | História com status "a fazer" |

#### Fluxo principal

1. O ator roda `prumo claude implementar HU-028` (ou a aba **Executar com o Claude**).
2. O sistema monta o prompt com a trilha da história (`prumo contexto`) e chama `claude -p` (`prumo_cli/claude.py`).
3. O Claude implementa; os hooks formatam, bloqueiam comandos perigosos e registram a atividade.
4. Se a mudança é significativa, o hook exige a revisão da documentação e de segurança antes de encerrar (RN-006).
5. O sistema grava o histórico com duração e custo.

#### Fluxos alternativos

- **FA-01 (passo 1):** sessão interativa: o ator usa `/implementar-historia` dentro do Claude Code.

#### Fluxos de exceção

- **FE-01:** um hook bloqueia (código 2); o Claude recebe o motivo e corrige o pedido.
- **FE-02:** limite de uso do Claude atingido: o sistema interrompe e registra a execução como falha.

### UC-005 — Orçar e acompanhar horas

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | — |
| Requisitos atendidos | RF-020, RF-021 |
| Regras de negócio | — |
| Telas | — |
| Pré-condições | Backlog com estimativas; valor da hora em `config/freelancer.json` ou no projeto |
| Pós-condições | `docs/orcamento.md` gerado; horas trabalhadas somadas |
| Gatilho | Proposta a enviar ou fechamento do mês |

#### Fluxo principal

1. O ator roda `prumo orcamento`.
2. O sistema soma as estimativas das histórias, separa os opcionais (Could) e aplica contingência e valor da hora (`prumo_cli/gestao.py`).
3. O ator roda `prumo horas`.
4. O sistema soma a atividade gravada pelos hooks em `.prumo/atividade.log`.

#### Fluxos alternativos

- **FA-01 (passo 1):** história sem estimativa: fica de fora da soma e aparece como pendente.

#### Fluxos de exceção

- **FE-01:** sem `.prumo/atividade.log`: o sistema avisa que ainda não há registro de atividade.

### UC-006 — Instalar e abrir o Prumo

| Item | Descrição |
|---|---|
| Ator principal | Freelancer |
| Atores secundários | GitHub Actions |
| Requisitos atendidos | RF-024, RF-025, RF-026, RF-027 |
| Regras de negócio | RN-007 |
| Telas | — |
| Pré-condições | Python 3.9+ ou Windows |
| Pós-condições | `prumo` no PATH e a interface aberta |
| Gatilho | Primeiro uso ou nova versão |

#### Fluxo principal

1. O ator clona o repositório e roda `powershell/instalar.ps1` (ou baixa `prumo.exe` e `prumo-app.exe` do Release).
2. O ator roda `prumo gui`.
3. O sistema sobe o servidor em 127.0.0.1 com um token novo e abre a janela (`prumo_cli/servidor.py`).
4. A interface chama `prumo --json` só para os comandos da lista `PERMITIDOS` (RN-007).

#### Fluxos alternativos

- **FA-01 (passo 3):** idioma: a interface segue o sistema, `PRUMO_IDIOMA` ou a escolha em **Meus dados** (`prumo_cli/i18n.py`).

#### Fluxos de exceção

- **FE-01:** corpo acima de 2 MB: o servidor responde 413 e descarta o resto.
<!-- prumo:gerado:fim -->
