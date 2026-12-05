# Mapa do código

> Gerado pelo Prumo em 01/12/2026 a partir do código que já existia (nada foi executado). Não edite: rode `python prumo.py mapear --atualizar` para refazer. A especificação em `docs/` descreve o sistema como ele é hoje; o procedimento está na skill `mapear-projeto-existente`.

## Resumo

|  |  |
|---|---|
| Stack detectada | Python + PowerShell |
| Perfil sugerido | automacao-bot |
| Gerenciador de pacotes | pip |
| Arquivos lidos | 240 |
| Pastas de código | `.githooks`, `prumo_cli`, `templates`, `tests`, `tools` |
| Git | sim |

## Linguagens

| Linguagem | Arquivos |
|---|---|
| Python | 36 |
| PowerShell | 3 |
| Shell | 1 |
| HTML | 1 |
| JavaScript | 1 |

## Frameworks e bibliotecas

Nenhum reconhecido pelos manifestos (package.json, pyproject.toml, composer.json...).

## Comandos usados pelos hooks

Detectados pelos manifestos e gravados em `projeto.prumo.json` → `comandos`. Confira se rodam na sua máquina.

| Uso | Comando |
|---|---|
| formatar | — |
| lint | — |
| testar | `python -m unittest discover -s tests` |

## Estrutura

```text
.github/
  workflows/
assets/
config/
docs/
  04-uml/
  adr/
  mudancas/
powershell/
prumo_cli/
  gui/
  i18n/
templates/
  agentes/
  catalogos/
  documentos/
  en/
  perfis/
tests/
tools/
build.ps1
build.sh
CLAUDE.md
especificacao.prumo.json
LICENSE
projeto.prumo.json
prumo
prumo.bat
prumo.py
prumo_app.py
README.md
```

## Arquivos-chave

- **Testes:** `tests/powershell.ps1`, `tests/test_i18n.py`, `tests/test_interface.py`, `tests/test_privacidade.py`, `tests/test_prumo.py`
- **Infraestrutura e CI:** `.github/workflows/ci.yml`
- **Configuração:** `config/freelancer.exemplo.json`, `config/projetos.json`

## Por onde começar a leitura

1. Manifestos e configuração (acima) para confirmar a stack.
2. Modelos e migrações → `docs/06-banco-de-dados.md` e `docs/04-uml/classes.md`.
3. Rotas, telas e testes → requisitos (RF), casos de uso (UC) e telas (TL).
4. Infraestrutura → `docs/07-arquitetura.md` e `docs/04-uml/implantacao.md`.
