# Especificação de Requisitos — Prumo

| Campo | Valor |
|---|---|
| Cliente | — (código aberto, MIT) |
| Versão | 0.1 |
| Data | 01/12/2026 |
| Status | Rascunho |

<!--
Regras de identificação (usadas pela rastreabilidade do Prumo):
- Requisito funcional: RF-001, —...
- Requisito não funcional: RNF-001...
- Regra de negócio: RN-001...
Cada ID é definido uma única vez, na primeira coluna da tabela.
Prioridade no formato MoSCoW: Must, Should, Could, Won't. Must e Should = escopo base;
Could = opcional (orçado à parte); Won't = fora desta entrega.
Origem: Pedido (está no briefing), Reunião dd/mm, Premissa (cite a pergunta P-xx) ou Sugestão técnica.
Escreva requisitos verificáveis: "O sistema deve..." com um único comportamento por linha.
-->

## 1. Requisitos funcionais

<!-- prumo:gerado:rf h=0ea08692 -->
| ID | Descrição | Prioridade | Origem |
|---|---|---|---|
| RF-001 | O sistema deve permitir criar um projeto a partir de um perfil, com documentos, kit do Claude e git (Freelancer). | Must | Código: prumo_cli/projeto.py |
| RF-002 | O sistema deve permitir instalar o Prumo num projeto que já tem código sem sobrescrever arquivos (Freelancer). Regras: RN-005. | Must | Código: prumo_cli/mapear.py |
| RF-003 | O sistema deve permitir detectar linguagens, stack, comandos e arquivos-chave de um código existente sem executá-lo (Freelancer). | Must | Código: prumo_cli/mapear.py |
| RF-004 | O sistema deve permitir listar perfis, ferramentas por linguagem e projetos recentes (Freelancer). | Must | Código: prumo_cli/cli.py |
| RF-005 | O sistema deve permitir acrescentar ao projeto um documento do catálogo (Freelancer). | Must | Código: prumo_cli/projeto.py |
| RF-006 | O sistema deve permitir preencher o formulário de especificação, com IDs atribuídos ao gravar (Freelancer). Regras: RN-003. | Must | Código: prumo_cli/formulario.py |
| RF-007 | O sistema deve permitir responder uma entrevista guiada que completa o formulário (Freelancer). | Must | Código: prumo_cli/entrevista.py |
| RF-008 | O sistema deve permitir gerar os documentos a partir do formulário sem apagar o que foi editado (Freelancer). Regras: RN-004. | Must | Código: prumo_cli/geracao.py |
| RF-009 | O sistema deve permitir validar lacunas, diagramas Mermaid, IDs e estilo dos documentos (Freelancer). Regras: RN-002. | Must | Código: prumo_cli/validacao.py |
| RF-010 | O sistema deve permitir aprovar e liberar documentos (Freelancer). Regras: RN-001. | Must | Código: prumo_cli/projeto.py |
| RF-011 | O sistema deve permitir registrar decisões arquiteturais (ADR) e pedidos de mudança (CM) (Freelancer). | Must | Código: prumo_cli/projeto.py |
| RF-012 | O sistema deve permitir gerar a matriz de rastreabilidade com os problemas de cobertura (Freelancer). | Must | Código: prumo_cli/rastreio.py |
| RF-013 | O sistema deve permitir imprimir só a trilha de documentos ligada a um ou mais IDs (Claude Code). | Must | Código: prumo_cli/validacao.py |
| RF-014 | O sistema deve permitir extrair os diagramas Mermaid para arquivos .mmd (Freelancer). | Must | Código: prumo_cli/validacao.py |
| RF-015 | O sistema deve permitir instalar, comparar e regenerar o kit de skills, subagentes, hooks e settings.json (Freelancer). | Must | Código: prumo_cli/projeto.py |
| RF-016 | O sistema deve permitir exportar as instruções do projeto para Codex, Gemini, Copilot e Cursor (Freelancer). | Must | Código: prumo_cli/gestao.py |
| RF-017 | O sistema deve permitir enviar uma tarefa ao Claude Code em modo não interativo, com saída ao vivo e histórico (Freelancer). | Must | Código: prumo_cli/claude.py |
| RF-018 | O sistema deve permitir bloquear comandos destrutivos, leitura de segredos e edição de documentos aprovados (Claude Code). Regras: RN-001. | Must | Código: templates/agentes/claude/hooks/guarda_comandos.py |
| RF-019 | O sistema deve permitir exigir revisão da documentação e de segurança depois de uma mudança significativa (Claude Code). Regras: RN-006. | Must | Código: templates/agentes/claude/hooks/revisao_pos_mudanca.py |
| RF-020 | O sistema deve permitir somar as estimativas do backlog num orçamento (Freelancer). | Must | Código: prumo_cli/gestao.py |
| RF-021 | O sistema deve permitir somar as horas trabalhadas registradas pelos hooks (Freelancer). | Must | Código: prumo_cli/gestao.py |
| RF-022 | O sistema deve permitir fazer uma varredura estática de falhas comuns de segurança (Freelancer). | Must | Código: prumo_cli/seguranca.py |
| RF-023 | O sistema deve permitir sincronizar o inventário de telas com um arquivo do Figma (Freelancer). | Should | Código: prumo_cli/figma.py |
| RF-024 | O sistema deve permitir operar o Prumo por uma interface gráfica local (Freelancer). Regras: RN-007. | Must | Código: prumo_cli/servidor.py |
| RF-025 | O sistema deve permitir usar a CLI e a interface em português ou inglês e criar projetos em inglês (Freelancer). | Must | Código: prumo_cli/i18n.py |
| RF-026 | O sistema deve permitir usar o Prumo pelo PowerShell (Freelancer). | Should | Código: powershell/Prumo.psm1 |
| RF-027 | O sistema deve permitir instalar o Prumo no Windows por executável, sem Python (Freelancer). | Should | Código: build.ps1 |
| RF-028 | O sistema deve permitir escolher no formulário quais skills e hooks entram no kit (Freelancer). | Could | Premissa: docs/formulario-de-especificacao.md, seção 9 |
| RF-029 | O sistema deve permitir derivar o kit das respostas do formulário (integrações, login, stack) (Freelancer). | Could | Premissa: docs/formulario-de-especificacao.md, seção 9 |
| RF-030 | O sistema deve permitir ver na aba Documentos se cada bloco veio do formulário ou foi editado (Freelancer). | Could | Premissa: docs/formulario-de-especificacao.md, seção 9 |
| RF-031 | O sistema deve permitir preencher o formulário com o Claude a partir das anotações do cliente (Freelancer). | Could | Premissa: docs/formulario-de-especificacao.md, seção 9 |
<!-- prumo:gerado:fim -->

## 2. Requisitos não funcionais

<!-- Categorias usuais: desempenho, segurança, usabilidade, acessibilidade, disponibilidade,
compatibilidade (navegadores/dispositivos), manutenibilidade, LGPD/privacidade. -->

<!-- prumo:gerado:rnf h=9c5919f3 -->
| ID | Categoria | Descrição | Métrica / critério |
|---|---|---|---|
| RNF-001 | Portabilidade | Só a biblioteca padrão do Python 3.9+; nada de `pip` | Nenhum pacote externo importado (`prumo_cli/`, hooks) |
| RNF-002 | Privacidade | Nada pessoal do autor ou da máquina dele vai para o repositório | `.githooks/privacidade.py` sem achados no commit, no push e no CI |
| RNF-003 | Disponibilidade | Funciona offline; o Mermaid vem embutido (`prumo_cli/gui/mermaid.min.js`) | Rede só no Figma e no próprio Claude Code |
| RNF-004 | Segurança | Servidor da interface só em 127.0.0.1, com token aleatório por sessão (`prumo_cli/servidor.py`) | Chamada sem token: 403 |
| RNF-005 | Desempenho | Hooks rápidos, sem rede e silenciosos quando não têm nada a dizer | Saída só para bloquear (código 2) ou avisar |
| RNF-006 | Acessibilidade | Paleta da interface com contraste WCAG e legível com daltonismo | `tools/cores.py` sem falhas |
| RNF-007 | Internacionalização | Todo texto da CLI, da interface e dos modelos tem versão em inglês | `tools/i18n.py` sem pendências |
| RNF-008 | Compatibilidade | Windows (PowerShell 5.1 e 7), Linux e macOS | CI nos três sistemas (`.github/workflows/ci.yml`) |
| RNF-009 | Manutenibilidade | Perfis, modelos e catálogos são arquivos editáveis, sem mexer em código | Testes criam todos os perfis sem `{{...}}` nem IDs órfãos |
<!-- prumo:gerado:fim -->

## 3. Regras de negócio

<!-- prumo:gerado:rn h=5c47b831 -->
| ID | Regra | Exemplo |
|---|---|---|
| RN-001 | Documento aprovado não muda; alteração só por pedido de mudança (CM) | o hook bloqueia Edit em docs/02-requisitos.md aprovado |
| RN-002 | Cada ID é definido uma única vez: primeira coluna de tabela ou título ### ID | RF-004 definido em 02-requisitos.md e só citado nos demais |
| RN-003 | ID atribuído ao gravar o formulário nunca é renumerado | apagar RF-003 deixa o buraco; o próximo é RF-010 se ultimo_id.RF = 9 |
| RN-004 | Bloco prumo:gerado editado não é reescrito; só recebe itens novos | o Claude completou critérios em rf; `prumo gerar` só acrescenta RF-012 |
| RN-005 | Num projeto existente nada do cliente é sobrescrito | CLAUDE.md do cliente ganha só um bloco com @CLAUDE.prumo.md |
| RN-006 | Mudança significativa obriga revisão de documentação e segurança antes de encerrar | 3 arquivos de código ou 80 linhas alteradas |
| RN-007 | A interface só executa comandos da lista PERMITIDOS, com o token da sessão | chamada sem X-Prumo-Token: 403; corpo acima de 2 MB: 413 |
<!-- prumo:gerado:fim -->

## 4. Glossário

<!-- Termo do negócio usado mais de uma vez: defina aqui, uma vez. Os outros documentos usam o termo sem redefinir. -->

<!-- prumo:gerado:glossario h=5a2a9b2f -->
| Termo | Definição |
|---|---|
| Perfil | Modelo de projeto (api-rest, web-fullstack...) com documentos, stack sugerida e convenções |
| Kit | Skills, subagentes, hooks e settings.json do Claude Code instalados em cada projeto |
| Lacuna | Trecho marcado para completar: PREENCHER entre colchetes (FILL em inglês) |
| Bloco gerado | Trecho entre os marcadores prumo:gerado, escrito a partir do formulário e selado com hash |
| Trilha | Recorte da especificação ligado a um ID, impresso por `prumo contexto` |
| Projeto mapeado | Projeto que já tinha código quando o Prumo foi instalado (`prumo mapear`) |
<!-- prumo:gerado:fim -->
