# Backlog — Prumo

<!--
Histórias de usuário (HU-001...) agrupadas em épicos (EP-01...).
No bloco de cada história, cite os casos de uso (UC) e requisitos (RF) atendidos.
A estimativa em horas alimenta `prumo orcamento`; use o formato "**Estimativa:** 6h".
Prioridade Must/Should = escopo base; Could = opcional, somado à parte pelo `prumo orcamento`
(fica fora do total); Won't não entra no orçamento.
Estados: a fazer, em andamento, em revisão, concluída.
-->

## 1. Épicos

<!-- prumo:gerado:epicos h=f69655a6 -->
| ID | Épico | Objetivo | Marco de entrega |
|---|---|---|---|
| EP-01 | Formulário: fases 3 a 5 | Fechar o desenho de `docs/formulario-de-especificacao.md` (seções 6 e 9) | — |
<!-- prumo:gerado:fim -->

## 2. Marcos de entrega

<!-- prumo:gerado:marcos h=9e5bb6bd -->
Não se aplica: projeto de código aberto, sem marcos de pagamento. Cada história sai num PR próprio.
<!-- prumo:gerado:fim -->

## 3. Histórias

<!-- prumo:gerado:historias h=e493fcf7 -->
### HU-028 — Escolher no formulário quais skills e hooks entram no kit

**Épico:** EP-01 · **Casos de uso:** UC-001 · **Requisitos:** RF-028

**Como** Freelancer, **quero** escolher no formulário quais skills e hooks entram no kit **para** instalar só o que o projeto usa e carregar menos descrições de skill por sessão.

**Critérios de aceite:**

- **Dado** um projeto com o passo Kit aberto, **quando** desmarco uma skill, **então** `projeto.prumo.json` → `kit.excluir` a recebe e `prumo agentes` não a instala.
- **Dado** uma skill condicionada em `kit.json`, **quando** a marco à mão, **então** ela entra em `kit.incluir` e é instalada.

**Estimativa:** 12h · **Prioridade:** Could · **Status:** a fazer

### HU-029 — Derivar o kit das respostas do formulário (integrações, login, stack)

**Épico:** EP-01 · **Casos de uso:** UC-001 · **Requisitos:** RF-029

**Como** Freelancer, **quero** derivar o kit das respostas do formulário (integrações, login, stack) **para** receber skills e hooks já ajustados às integrações e à stack escolhidas.

**Critérios de aceite:**

- **Dado** um formulário com a integração `pagamento-pix`, **quando** rodo `prumo gerar`, **então** `.env.example`, `hooks.caminhos_sensiveis` e as skills da integração saem do catálogo.
- **Dado** uma stack do catálogo, **quando** rodo `prumo gerar`, **então** `comandos` e `permissions.allow` vêm preenchidos.

**Estimativa:** 32h · **Prioridade:** Could · **Status:** a fazer

### HU-030 — Ver na aba Documentos se cada bloco veio do formulário ou foi editado

**Épico:** EP-01 · **Casos de uso:** UC-001 · **Requisitos:** RF-030

**Como** Freelancer, **quero** ver na aba Documentos se cada bloco veio do formulário ou foi editado **para** saber o que o Claude ou eu já editamos antes de gerar de novo.

**Critérios de aceite:**

- **Dado** um documento com blocos `prumo:gerado`, **quando** o abro na aba Documentos, **então** cada bloco mostra "do formulário" ou "editado no documento".

**Estimativa:** 4h · **Prioridade:** Could · **Status:** a fazer

### HU-031 — Preencher o formulário com o Claude a partir das anotações do cliente

**Épico:** EP-01 · **Casos de uso:** UC-001 · **Requisitos:** RF-031

**Como** Freelancer, **quero** preencher o formulário com o Claude a partir das anotações do cliente **para** transformar anotações soltas em especificação sem digitar o formulário.

**Critérios de aceite:**

- **Dado** anotações do cliente em `docs/00-briefing.md`, **quando** rodo a tarefa do Claude, **então** sai um JSON que `prumo formulario validar` aceita.
- **Dado** o JSON proposto, **quando** reviso na interface, **então** nada é gravado sem a minha confirmação.

**Estimativa:** 32h · **Prioridade:** Could · **Status:** a fazer
<!-- prumo:gerado:fim -->

## 4. Definição de Preparado (DoR)

- Casos de uso e telas da história especificados e sem lacunas.
- Critérios de aceite verificáveis.
- Dependências identificadas.

## 5. Definição de Pronto (DoD)

- Código implementado conforme os documentos de especificação.
- Testes automatizados cobrindo os critérios de aceite (casos CT-xxx em 09-plano-de-testes.md).
- `prumo validar` sem erros e rastreabilidade atualizada.
- Revisão de conformidade feita (skill `revisar-conformidade`).
- Commit referenciando a história (ex.: `feat(HU-xxx): ...`).
