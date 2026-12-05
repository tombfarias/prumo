# Prumo — instruções para desenvolver o próprio Prumo

O Prumo é um kit em Python (só biblioteca padrão, 3.9+) que cria e mantém projetos freelance com especificação,
rastreabilidade e um kit de agentes (skills, subagentes, hooks) para o Claude Code. Visão geral em `docs/arquitetura-do-prumo.md`.

## Mapa

- `prumo_cli/` — CLI (`cli.py`), criação de projetos (`projeto.py`), rastreabilidade (`rastreio.py`), validação e
  contexto (`validacao.py`), avisos de estilo (`estilo.py`, regras em `docs/guia-de-escrita.md`), projetos existentes e stacks fora dos perfis (`mapear.py`),
  orçamento/horas/exportação (`gestao.py`), resumo para o cliente (`resumo.py`), Figma (`figma.py`), segurança (`seguranca.py`),
  formulário de especificação (`formulario.py`, desenho em `docs/formulario-de-especificacao.md`), entrevista guiada (`entrevista.py`), importação do anúncio do cliente (`importar.py`) e geração dos documentos a partir dele (`geracao.py`: marcadores, hash e mesclagem; `geradores.py`: conteúdo de cada bloco),
  idioma e tradução (`i18n.py`, catálogo `i18n/en.json`), ponte com o Claude Code (`claude.py`), servidor da interface (`servidor.py`) e a interface (`gui/index.html`, HTML/CSS/JS puro,
  com o `mermaid.min.js` embutido para desenhar diagramas).
- `templates/documentos/` — modelos de especificação; `templates/en/` — os mesmos modelos, kit e convenções em inglês; `templates/perfis/` — perfis e convenções por stack;
  `templates/catalogos/` — opções do formulário (stacks, integrações, logins, RNFs, tipos de campo) e o que cada uma implica, as perguntas da entrevista (`entrevista.json`)
  e `ferramentas.json` (comandos e convenções por linguagem, usados por `prumo mapear` e `--stack`);
  `templates/agentes/` — AGENTS.md, CLAUDE.md, skills, subagentes, hooks e settings copiados para cada projeto.
- `.githooks/` — guarda de privacidade (`privacidade.py`) usado pelos hooks do git (instalados em `.git/hooks`), pelo hook do Claude (`.claude/settings.json`) e pelo CI.
- `tools/cores.py` — verifica a paleta da interface (contraste WCAG e daltonismo); roda nos testes. `tools/i18n.py` — lista textos sem tradução no catálogo.
- `powershell/` — módulo `Prumo.psm1` e instalador. `build.ps1` — executáveis. `.github/workflows/ci.yml` — testes e build.

## Especificação do próprio Prumo

O Prumo se documenta com ele mesmo (projeto mapeado). Fonte: `especificacao.prumo.json`; documentos: `docs/00`–`12`, `docs/adr/`.
Para uma tarefa, leia só a trilha: `python prumo.py contexto RF-008` (não o `docs/` inteiro).

- Funcionalidade nova: acrescente-a em `especificacao.prumo.json` (origem `Código: arquivo` se já existe; senão vira HU),
  rode `python prumo.py gerar`, complete as lacunas e rode `python prumo.py validar` (0 erros e 0 avisos) e `python prumo.py rastreabilidade`.
- Decisão de arquitetura: `python prumo.py adr "título"`. Manual novo em `docs/`: acrescente-o em `projeto.prumo.json` → `docs_ignorar`.

## Regras

- **O repositório é público (licença MIT).** Nada pessoal do autor ou da máquina dele vai para o GitHub (arquivos, commits, PRs, issues, releases): siga a skill `projeto-publico`. Em cada clone, `python .githooks/privacidade.py instalar`; nunca use `--no-verify`.
- Sem dependências externas no Prumo: só a biblioteca padrão (o executável empacota tudo).
- Todo texto voltado ao usuário em português do Brasil, curto e exato: siga `docs/guia-de-escrita.md` em modelos, skills e convenções.
- Texto novo na CLI ou na interface: tradução em `prumo_cli/i18n/en.json` (`python tools/i18n.py --json`). Modelo, skill, subagente ou convenção nova ou alterada: versão em `templates/en/` no mesmo PR. Texto novo num catálogo (`templates/catalogos/`): tradução em `templates/en/catalogos/textos.json`.
- Mudou modelo, perfil, hook ou skill? Rode `python -m unittest discover -s tests -v` (os testes criam projetos de todos os perfis
  e validam que não sobram marcadores `{{...}}` nem IDs órfãos).
- Hooks (`templates/agentes/claude/hooks/`) rodam no computador do usuário: só biblioteca padrão, nada de rede, rápidos e
  silenciosos quando não têm nada a dizer. Código de saída 2 bloqueia; mensagens em stderr.
- Arquivos `.ps1`/`.psm1` são gravados em UTF-8 **com BOM** (o Windows PowerShell 5.1 precisa disso para ler acentos).
- Mudou cor da interface? Rode `python tools/cores.py`. Mudou algo importante? Atualize a documentação (`docs/`, README, este arquivo) no mesmo PR.
- Skills deste repositório: `gerar-executavel`, `criar-perfil`, `criar-modelo-documento`, `usar-prumo` e `projeto-publico`.
