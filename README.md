<p align="center"><img src="assets/prumo.png" width="96" alt=""></p>

# Prumo

**Especificação primeiro, código alinhado.** O Prumo é um sistema para projetos freelance que gera documentação de especificação detalhada (visão, requisitos, casos de uso, UML, banco de dados, arquitetura, backlog, testes, segurança, proposta), monta o kit de agentes de IA de cada projeto (skills, subagentes e hooks do Claude Code, com instruções para Codex, Gemini, Copilot e Cursor) e mantém tudo coerente com o código por meio de IDs rastreáveis.

O nome vem do fio de prumo, a ferramenta que mantém a obra alinhada. No Prumo, o que fica alinhado é o código com a especificação.

## O que ele faz

| | |
|---|---|
| **Perfis de projeto** | API REST, aplicação web full-stack, sistema de gestão, site institucional, automação/bot, app mobile e mínimo, cada um com documentos, stack sugerida e convenções próprias |
| **Projetos existentes e stacks livres** | `prumo mapear` detecta a stack de um código que já existe e instala o kit sem sobrescrever nada; `--stack` reconhece Go, Rust, Elixir, Ruby, Java, .NET e outras e ajusta comandos e convenções |
| **Do anúncio à especificação** | `prumo importar` (ou **Importar anúncio** na interface) lê o anúncio do 99Freelas, preenche o formulário (com o Claude Code, se instalado, ou sem IA) e lista as perguntas que faltam; a entrevista guiada completa o resto |
| **Especificação rastreável** | IDs `RF`, `RN`, `UC`, `TL`, `HU`, `CT`, `SEG`, `ADR`, `CM` ligados entre si e ao código; matriz de rastreabilidade gerada |
| **UML completa e banco em Mermaid** | Os 14 diagramas da UML 2.5 (estruturais e comportamentais) e o diagrama ER, validados automaticamente |
| **Kit de agentes** | Até 18 skills (do levantamento de requisitos à revisão de segurança), 4 subagentes e 7 hooks em cada projeto criado |
| **Guarda-corpos** | Hooks bloqueiam comandos destrutivos, acesso a `.env` e edição de documentos aprovados pelo cliente |
| **Mudanças significativas** | Ao fim de uma mudança relevante, o Claude é obrigado a atualizar a documentação e procurar falhas de segurança |
| **Economia de tokens** | `prumo contexto HU-003` carrega só a trilha necessária; regras e bloqueios de leitura evitam desperdício |
| **Claude pelo terminal** | `prumo claude <tarefa>` e o módulo PowerShell (`Send-Claude`, `Invoke-PrumoTarefa`) disparam o Claude Code sem abrir o editor |
| **Figma** | Servidor MCP do Figma configurado, inventário de telas sincronizado pela API e diagramas publicados no FigJam |
| **Gestão freelance** | Orçamento a partir das estimativas do backlog, horas trabalhadas registradas pelos hooks, proposta, resumo curto para o cliente (`prumo resumo`) e checklist de entrega |
| **Interface gráfica** | Em HTML/CSS/JS puro, abre em janela própria: prontidão do projeto, editor de documentos com diagramas desenhados, kit do Claude, configurações, paleta de comandos (Ctrl+K) e tema claro/escuro com paleta acessível |
| **Português e inglês** | Interface e CLI no idioma do sistema (ou o que você escolher); projetos com documentos e kit do Claude em inglês com `--idioma en` |
| **Executável** | `prumo.exe` e `prumo-app.exe` para Windows, gerados pelo GitHub Actions ou pelo `build.ps1` |

## Começo rápido

Requisitos: Python 3.9+, Git e o [Claude Code](https://docs.claude.com/en/docs/claude-code/overview) com login feito (`claude` uma vez). Nada de `pip`: o Prumo usa só a biblioteca padrão e roda offline. Sem Python no Windows, baixe `prumo.exe` e `prumo-app.exe` da página de *Releases*.

**1. Instale**

Windows (PowerShell):

```powershell
git clone https://github.com/tombfarias/prumo C:\Prumo
cd C:\Prumo
powershell -ExecutionPolicy Bypass -File .\powershell\instalar.ps1 -AdicionarAoPath
```

Abra **um terminal novo** (o PATH só vale nele). Sem o instalador, use `C:\Prumo\prumo.bat` no lugar de `prumo`.

Linux/macOS:

```bash
git clone https://github.com/tombfarias/prumo ~/prumo
~/prumo/prumo --versao        # use ~/prumo/prumo no lugar de prumo
```

**2. Crie o projeto**, pela interface ou pelo terminal:

```powershell
prumo gui                     # interface: Novo projeto, preencha nome, cliente, pasta e perfil
prumo perfis                  # lista os perfis (api-rest, web-fullstack, sistema-gestao, ...)
prumo novo D:\Projetos\loja-da-ana --perfil web-fullstack --nome "Loja da Ana" --cliente "Ana Doces"
```

**3. Especifique com o Claude**

```powershell
cd D:\Projetos\loja-da-ana
claude                        # no Claude Code, rode /especificar-projeto
prumo status                  # prontidão dos documentos
```

Antes, cole o anúncio do cliente em **Importar anúncio** (ou `prumo importar`), responda a **Entrevista guiada** (ou `prumo entrevista`) e preencha a aba **Formulário** da interface (e clique em **Gerar documentos**) ou cole o que o cliente disse em `docs/00-briefing.md`. Passo a passo completo em [Guia rápido](docs/guia-rapido.md); instalação detalhada em [Instalação](docs/instalacao.md).

## Documentação

| Guia | Conteúdo |
|---|---|
| [Instalação](docs/instalacao.md) | Python ou executável, PowerShell, PATH, Claude Code |
| [Guia rápido](docs/guia-rapido.md) | Do zero ao primeiro projeto especificado |
| [Fluxo de trabalho freelance](docs/fluxo-de-trabalho.md) | Do primeiro contato com o cliente à entrega |
| [Referência de comandos](docs/comandos.md) | Todos os comandos e opções da CLI |
| [Interface gráfica](docs/interface-grafica.md) | Telas, atalhos e funcionamento |
| [PowerShell e Claude](docs/powershell-e-claude.md) | `prumo claude`, `Send-Claude`, `Invoke-PrumoTarefa`, automação |
| [Agentes, skills e hooks](docs/agentes-skills-hooks.md) | O que é instalado em cada projeto e como personalizar |
| [Rastreabilidade](docs/ids-e-rastreabilidade.md) | Convenção de IDs, matriz, contexto compacto |
| [Figma](docs/figma.md) | MCP, inventário de telas, FigJam |
| [Segurança e mudanças](docs/seguranca-e-mudancas.md) | Mudanças significativas, revisão de segurança, aprovação e controle de escopo |
| [Guia de escrita](docs/guia-de-escrita.md) | Regras de concisão dos documentos gerados e avisos de estilo |
| [Economia de tokens](docs/economia-de-tokens.md) | Como o Prumo reduz o consumo sem perder qualidade |
| [Configuração](docs/configuracao.md) | `projeto.prumo.json` e `config/freelancer.json` |
| [Perfis e modelos](docs/perfis-e-modelos.md) | Perfis disponíveis, documentos e como criar novos |
| [Executável](docs/executavel.md) | Geração do `.exe` local e pelo GitHub Actions |
| [Solução de problemas](docs/solucao-de-problemas.md) | Erros comuns e como resolver |
| [Arquitetura do Prumo](docs/arquitetura-do-prumo.md) | Para quem vai evoluir o próprio Prumo |

**Especificação do próprio Prumo**, feita com o Prumo (`prumo mapear` + formulário + `prumo gerar`): [visão](docs/01-visao.md), [requisitos](docs/02-requisitos.md), [casos de uso](docs/03-casos-de-uso.md), [sequência](docs/04-uml/sequencia.md), [backlog](docs/08-backlog.md), [plano de testes](docs/09-plano-de-testes.md), [segurança](docs/12-seguranca.md), [decisões (ADR)](docs/adr/), [mapa do código](docs/00-mapa-do-codigo.md) e [matriz de rastreabilidade](docs/rastreabilidade.md).

## In English

Prumo speaks English too. The interface and the CLI follow your system language (or `PRUMO_IDIOMA=en`, or **My details → Interface language**),
and `prumo novo PASTA --idioma en` creates a project whose documents, `AGENTS.md`, `CLAUDE.md`, skills, subagents and hook
messages are in English (gaps are marked `[FILL: ...]`). IDs (`RF-001`, `UC-001`...), commands and file names stay the same.
Details in [Configuração](docs/configuracao.md#idioma).

## Licença

[MIT](LICENSE): use, copie, modifique e distribua, mantendo o aviso de copyright e a licença.
A interface inclui o [Mermaid](https://github.com/mermaid-js/mermaid) (MIT, `prumo_cli/gui/mermaid.LICENSE.txt`).

## Contribuir

O repositório é público. Antes do primeiro commit, ative o guarda de privacidade, que impede que dados pessoais ou da
sua máquina cheguem ao GitHub:

```bash
python .githooks/privacidade.py instalar
git config user.name "<login-do-github>"
git config user.email "<id>+<login-do-github>@users.noreply.github.com"
python .githooks/privacidade.py tudo
```

Termos pessoais que a máquina não revela sozinha (nome completo, telefone, clientes) vão em `~/.prumo/privado.txt`,
fora do repositório. Detalhes em [Arquitetura do Prumo](docs/arquitetura-do-prumo.md#repositório-público-e-privacidade).
