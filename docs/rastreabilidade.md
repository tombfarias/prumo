# Matriz de Rastreabilidade — Prumo

> Gerado por `prumo rastreabilidade` em 01/12/2026. Não edite à mão: rode o comando de novo.

## Resumo

| Tipo | Quantidade |
|---|---|
| Requisito não funcional | 9 |
| Regra de negócio | 7 |
| Requisito funcional | 31 |
| Caso de uso | 6 |
| História | 4 |
| Caso de teste | 20 |
| Épico | 1 |
| Decisão arquitetural | 7 |

## Requisitos → casos de uso → telas → histórias → testes → código

| Requisito | Descrição | Casos de uso | Telas | Histórias | Testes | Código |
|---|---|---|---|---|---|---|
| RNF-001 | Portabilidade | — | — | — | — | — |
| RNF-002 | Privacidade | — | — | — | CT-019 | — |
| RNF-003 | Disponibilidade | — | — | — | — | — |
| RNF-004 | Segurança | — | — | — | CT-017 | — |
| RNF-005 | Desempenho | — | — | — | — | — |
| RNF-006 | Acessibilidade | — | — | — | CT-020 | — |
| RNF-007 | Internacionalização | — | — | — | CT-018 | — |
| RNF-008 | Compatibilidade | — | — | — | — | — |
| RNF-009 | Manutenibilidade | — | — | — | CT-001 | — |
| RF-001 | O sistema deve permitir criar um projeto a partir de um perfil, com documentos,  | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | CT-001 | — |
| RF-002 | O sistema deve permitir instalar o Prumo num projeto que já tem código sem sobre | UC-002 | — | — | CT-002 | — |
| RF-003 | O sistema deve permitir detectar linguagens, stack, comandos e arquivos-chave de | UC-002 | — | — | CT-002 | — |
| RF-004 | O sistema deve permitir listar perfis, ferramentas por linguagem e projetos rece | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | — | — |
| RF-005 | O sistema deve permitir acrescentar ao projeto um documento do catálogo (Freelan | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | — | — |
| RF-006 | O sistema deve permitir preencher o formulário de especificação, com IDs atribuí | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | CT-003 | — |
| RF-007 | O sistema deve permitir responder uma entrevista guiada que completa o formulári | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | CT-004 | — |
| RF-008 | O sistema deve permitir gerar os documentos a partir do formulário sem apagar o  | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | CT-005 | — |
| RF-009 | O sistema deve permitir validar lacunas, diagramas Mermaid, IDs e estilo dos doc | UC-001, UC-002 | — | HU-028, HU-029, HU-030, HU-031 | CT-001, CT-006 | — |
| RF-010 | O sistema deve permitir aprovar e liberar documentos (Freelancer). Regras: RN-00 | UC-003 | — | — | CT-007 | — |
| RF-011 | O sistema deve permitir registrar decisões arquiteturais (ADR) e pedidos de muda | UC-003 | — | — | — | — |
| RF-012 | O sistema deve permitir gerar a matriz de rastreabilidade com os problemas de co | UC-003 | — | — | CT-008 | — |
| RF-013 | O sistema deve permitir imprimir só a trilha de documentos ligada a um ou mais I | UC-004 | — | — | CT-008 | — |
| RF-014 | O sistema deve permitir extrair os diagramas Mermaid para arquivos .mmd (Freelan | UC-001 | — | HU-028, HU-029, HU-030, HU-031 | — | — |
| RF-015 | O sistema deve permitir instalar, comparar e regenerar o kit de skills, subagent | UC-004 | — | — | CT-009 | — |
| RF-016 | O sistema deve permitir exportar as instruções do projeto para Codex, Gemini, Co | UC-004 | — | — | CT-010 | — |
| RF-017 | O sistema deve permitir enviar uma tarefa ao Claude Code em modo não interativo, | UC-004 | — | — | CT-011 | — |
| RF-018 | O sistema deve permitir bloquear comandos destrutivos, leitura de segredos e edi | UC-004 | — | — | CT-012 | — |
| RF-019 | O sistema deve permitir exigir revisão da documentação e de segurança depois de  | UC-004 | — | — | CT-013 | — |
| RF-020 | O sistema deve permitir somar as estimativas do backlog num orçamento (Freelance | UC-005 | — | — | CT-014 | — |
| RF-021 | O sistema deve permitir somar as horas trabalhadas registradas pelos hooks (Free | UC-005 | — | — | CT-014 | — |
| RF-022 | O sistema deve permitir fazer uma varredura estática de falhas comuns de seguran | UC-004 | — | — | CT-015 | — |
| RF-023 | O sistema deve permitir sincronizar o inventário de telas com um arquivo do Figm | UC-004 | — | — | CT-016 | — |
| RF-024 | O sistema deve permitir operar o Prumo por uma interface gráfica local (Freelanc | UC-006 | — | — | CT-017 | — |
| RF-025 | O sistema deve permitir usar a CLI e a interface em português ou inglês e criar  | UC-006 | — | — | CT-018 | — |
| RF-026 | O sistema deve permitir usar o Prumo pelo PowerShell (Freelancer). | UC-006 | — | — | — | — |
| RF-027 | O sistema deve permitir instalar o Prumo no Windows por executável, sem Python ( | UC-006 | — | — | — | — |
| RF-028 | O sistema deve permitir escolher no formulário quais skills e hooks entram no ki | UC-001 | — | HU-028 | — | — |
| RF-029 | O sistema deve permitir derivar o kit das respostas do formulário (integrações,  | UC-001 | — | HU-029 | — | — |
| RF-030 | O sistema deve permitir ver na aba Documentos se cada bloco veio do formulário o | UC-001 | — | HU-030 | — | — |
| RF-031 | O sistema deve permitir preencher o formulário com o Claude a partir das anotaçõ | UC-001 | — | HU-031 | — | — |

## Regras de negócio

| Regra | Descrição | Aplicada em | Testes | Código |
|---|---|---|---|---|
| RN-001 | Documento aprovado não muda; alteração só por pedido de mudança (CM) | UC-003, UC-004 | CT-007 | — |
| RN-002 | Cada ID é definido uma única vez: primeira coluna de tabela ou título ### ID | UC-001, UC-002 | CT-006 | — |
| RN-003 | ID atribuído ao gravar o formulário nunca é renumerado | UC-001 | CT-003 | — |
| RN-004 | Bloco prumo:gerado editado não é reescrito; só recebe itens novos | UC-001 | CT-005 | — |
| RN-005 | Num projeto existente nada do cliente é sobrescrito | UC-002 | CT-002 | — |
| RN-006 | Mudança significativa obriga revisão de documentação e segurança antes de encerr | UC-004 | CT-013 | — |
| RN-007 | A interface só executa comandos da lista PERMITIDOS, com o token da sessão | UC-006 | CT-017 | — |

## Casos de uso

| Caso de uso | Nome | Telas | Histórias | Código |
|---|---|---|---|---|
| UC-001 | Criar e especificar um projeto novo | — | HU-028, HU-029, HU-030, HU-031 | — |
| UC-002 | Mapear um projeto existente | — | — | — |
| UC-003 | Aprovar a especificação e controlar mudanças | — | — | — |
| UC-004 | Implementar uma história com o Claude | — | — | — |
| UC-005 | Orçar e acompanhar horas | — | — | — |
| UC-006 | Instalar e abrir o Prumo | — | — | — |

## Histórias

| História | Título | Status | Estimativa | Testes | Código |
|---|---|---|---|---|---|
| HU-028 | Escolher no formulário quais skills e hooks entram no kit | a fazer | 12h | — | — |
| HU-029 | Derivar o kit das respostas do formulário (integrações, logi | a fazer | 32h | — | — |
| HU-030 | Ver na aba Documentos se cada bloco veio do formulário ou fo | a fazer | 4h | — | — |
| HU-031 | Preencher o formulário com o Claude a partir das anotações d | a fazer | 32h | — | — |

## Problemas encontrados

Nenhum problema de rastreabilidade.
