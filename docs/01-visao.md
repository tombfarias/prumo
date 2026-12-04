# Documento de Visão — Prumo

| Campo | Valor |
|---|---|
| Cliente | — (código aberto, MIT) |
| Autor | tombfarias |
| Versão | 0.1 |
| Data | 01/12/2026 |
| Status | Rascunho |

<!--
Fonte: 00-briefing.md. Este documento define O QUE será construído e POR QUÊ,
sem entrar em COMO. Depois de aprovado pelo cliente, rode `prumo aprovar docs/01-visao.md`.
A partir daí, alterações só via controle de mudanças (`prumo mudanca "título"`).
-->

## 1. Propósito

<!-- prumo:gerado:proposito h=43e7bd43 -->
Gerar a documentação prévia de um projeto freelance e o kit de skills, subagentes e hooks que faz o Claude Code executar direto, sem fase de planejamento. Depois, manter código e especificação alinhados por IDs.
<!-- prumo:gerado:fim -->

## 2. Declaração do problema

<!-- prumo:gerado:problema h=2ebf9d61 -->
|  |  |
|---|---|
| **O problema de** | começar um projeto freelance com o Claude sem especificação nem regras |
| **afeta** | o freelancer e o cliente dele |
| **cujo impacto é** | tokens gastos planejando, código fora do combinado, escopo discutido depois da entrega |
| **uma solução bem-sucedida seria** | especificação rastreável e um kit de agentes prontos antes da primeira linha de código |
<!-- prumo:gerado:fim -->

## 3. Posicionamento do produto

**Para** freelancers que entregam software com o Claude Code **que** precisam executar sem gastar tokens planejando, **o** Prumo **é um** kit local de especificação e agentes **que** gera a documentação prévia e as regras do Claude de cada projeto. **Diferente de** pedir ao Claude que planeje a cada sessão, **nosso produto** decide uma vez, em documentos com IDs, e o kit faz o Claude seguir essas decisões.

## 4. Partes interessadas e usuários

<!-- prumo:gerado:partes-interessadas h=361b6b32 -->
| Parte interessada / usuário | Descrição | Responsabilidades ou interesses |
|---|---|---|
| Freelancer | Usa o Prumo pela CLI, pela interface ou pelo PowerShell | Especificar rápido, orçar e entregar o combinado |
| Cliente | Cliente do freelancer; aprova a especificação | Ver o escopo por escrito e aprovar antes do código |
| Claude Code | Agente que completa documentos e implementa, guiado pelo kit | sistema externo |
| Figma | API REST e servidor MCP; opcional | sistema externo |
| GitHub Actions | Roda os testes e gera os executáveis a cada push na main | sistema externo |
<!-- prumo:gerado:fim -->

## 5. Visão geral do produto

### 5.1 Principais capacidades

<!-- Capacidades de alto nível; viram requisitos funcionais detalhados em 02-requisitos.md. -->

<!-- prumo:gerado:capacidades h=2c3a44d0 -->
- **Projetos:** Criar um projeto a partir de um perfil, com documentos, kit do Claude e git. Instalar o Prumo num projeto que já tem código sem sobrescrever arquivos. Detectar linguagens, stack, comandos e arquivos-chave de um código existente sem executá-lo. Listar perfis, ferramentas por linguagem e projetos recentes. Acrescentar ao projeto um documento do catálogo.
- **Especificação:** Preencher o formulário de especificação, com IDs atribuídos ao gravar. Responder uma entrevista guiada que completa o formulário. Gerar os documentos a partir do formulário sem apagar o que foi editado. Validar lacunas, diagramas Mermaid, IDs e estilo dos documentos. Aprovar e liberar documentos. Registrar decisões arquiteturais (ADR) e pedidos de mudança (CM).
- **Rastreabilidade:** Gerar a matriz de rastreabilidade com os problemas de cobertura. Imprimir só a trilha de documentos ligada a um ou mais IDs. Extrair os diagramas Mermaid para arquivos .mmd.
- **Kit do Claude:** Instalar, comparar e regenerar o kit de skills, subagentes, hooks e settings.json. Exportar as instruções do projeto para Codex, Gemini, Copilot e Cursor. Enviar uma tarefa ao Claude Code em modo não interativo, com saída ao vivo e histórico. Bloquear comandos destrutivos, leitura de segredos e edição de documentos aprovados. Exigir revisão da documentação e de segurança depois de uma mudança significativa.
- **Gestão:** Somar as estimativas do backlog num orçamento. Somar as horas trabalhadas registradas pelos hooks. Fazer uma varredura estática de falhas comuns de segurança. Sincronizar o inventário de telas com um arquivo do Figma.
- **Acesso:** Operar o Prumo por uma interface gráfica local. Usar a CLI e a interface em português ou inglês e criar projetos em inglês. Usar o Prumo pelo PowerShell. Instalar o Prumo no Windows por executável, sem Python.
- **Formulário: fases 3 a 5:** Escolher no formulário quais skills e hooks entram no kit. Derivar o kit das respostas do formulário (integrações, login, stack). Ver na aba Documentos se cada bloco veio do formulário ou foi editado. Preencher o formulário com o Claude a partir das anotações do cliente.
<!-- prumo:gerado:fim -->

### 5.2 Perspectiva

Sistema independente, de código aberto. Integra com o Claude Code (`claude -p`, skills, subagentes e hooks) e, se o projeto quiser, com o Figma; exporta instruções para Codex, Gemini, Copilot e Cursor. Componentes e decisões em [arquitetura-do-prumo.md](arquitetura-do-prumo.md) e em `docs/adr/`.

## 6. Escopo

### 6.1 Dentro do escopo

<!-- prumo:gerado:dentro-do-escopo h=ea69d972 -->
- **Projetos:** RF-001, RF-002, RF-003, RF-004, RF-005
- **Especificação:** RF-006, RF-007, RF-008, RF-009, RF-010, RF-011
- **Rastreabilidade:** RF-012, RF-013, RF-014
- **Kit do Claude:** RF-015, RF-016, RF-017, RF-018, RF-019
- **Gestão:** RF-020, RF-021, RF-022, RF-023
- **Acesso:** RF-024, RF-025, RF-026, RF-027
<!-- prumo:gerado:fim -->

### 6.2 Fora do escopo

<!-- Essencial em projetos freelance: tudo o que o cliente pode presumir que está incluído e não está. -->

<!-- prumo:gerado:fora-do-escopo h=143db342 -->
- Serviço em nuvem, contas de usuário ou sincronização entre máquinas
- Dependências externas (pip, npm) no próprio Prumo
- Banco de dados: a especificação é Markdown versionado
- Edição simultânea por várias pessoas
- Escolher no formulário quais skills e hooks entram no kit (RF-028, opcional: orçado à parte)
- Derivar o kit das respostas do formulário (integrações, login, stack) (RF-029, opcional: orçado à parte)
- Ver na aba Documentos se cada bloco veio do formulário ou foi editado (RF-030, opcional: orçado à parte)
- Preencher o formulário com o Claude a partir das anotações do cliente (RF-031, opcional: orçado à parte)
<!-- prumo:gerado:fim -->

## 7. Premissas e dependências

<!-- Tudo o que foi suposto para poder especificar e estimar, e ainda depende de confirmação do cliente.
Cite a pergunta correspondente da seção 9 do briefing (P-xx). Sugestões técnicas (stack do perfil) também ficam aqui. -->

- O freelancer tem Python 3.9+ ou usa o executável do Windows.
- O Claude Code está instalado e com login feito (`claude`).
- Os hooks rodam com o Python da máquina de quem abre o projeto; por isso só usam a biblioteca padrão.

## 8. Restrições

<!-- Só o que o cliente impôs (prazo, orçamento, tecnologia, hospedagem, legislação). -->

<!-- prumo:gerado:restricoes h=affd0653 -->
- **Tecnologia:** Só a biblioteca padrão do Python 3.9+; interface em HTML/CSS/JS puro; funciona offline
- **Legal / LGPD:** Repositório público (MIT): nada pessoal do autor nem da máquina dele vai para o GitHub
<!-- prumo:gerado:fim -->

## 9. Critérios de sucesso

<!-- prumo:gerado:criterios-de-sucesso h=19c50330 -->
| Critério | Como medir | Meta |
|---|---|---|
| O Claude executa uma história sem replanejar | tarefas que começam pelo `prumo contexto` em vez de ler docs/ inteiro | todas as HU |
| Especificação pronta sem escrever Markdown à mão | blocos dos documentos preenchidos por `prumo gerar` | todos os da seção 5.2 do formulário |
| Instalação sem atrito | dependências externas do Prumo | zero |
<!-- prumo:gerado:fim -->

## 10. Riscos

| Risco | Probabilidade | Impacto | Mitigação |
|---|---|---|---|
| Mudança no formato de hooks, skills ou `settings.json` do Claude Code | Média | Alto | Kit montado a partir de `templates/agentes/`; os testes criam projetos de todos os perfis |
| Dado pessoal do autor publicado no repositório público | Média | Alto | Guarda de privacidade no git, no hook do Claude e no CI (`.githooks/privacidade.py`) |
| Documentos e código divergem com o tempo | Alta | Médio | IDs rastreáveis, `prumo validar` e o hook de revisão pós-mudança (RN-006) |
| Diferenças entre Windows, Linux e macOS | Média | Médio | CI nos três sistemas; `.ps1` em UTF-8 com BOM |
