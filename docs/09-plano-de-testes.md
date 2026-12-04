# Plano de Testes — Prumo

<!--
Casos de teste CT-001... No bloco de cada caso, cite o que ele verifica (HU, UC, RF, RN).
Sempre que o teste for automatizado, cite também o arquivo de teste e escreva o ID do CT
em um comentário dentro do teste (ex.: `// CT-001`), para a rastreabilidade encontrar.
-->

## 1. Estratégia

Testes automatizados em `unittest`, sem rede e sem dependências, em pastas temporárias. O CI roda a suíte em Windows,
Linux e macOS a cada push (`.github/workflows/ci.yml`). Comando: `python -m unittest discover -s tests -v`.

| Nível | Ferramenta | Escopo | Meta |
|---|---|---|---|
| Unitário | `unittest` | Parser de IDs, estilo, formulário, geradores, detecção de stack | Toda RN com caso de teste |
| Integração | `unittest` + `subprocess` | CLI com `--json`, hooks com entrada real do Claude Code, servidor HTTP local, git | Todo comando da CLI |
| Ponta a ponta | `unittest` + dublê do `claude` | Projeto de cada perfil criado, gerado e validado; `prumo claude` com um executável falso | Todos os perfis, em português e inglês |

## 2. Ambientes e dados de teste

- Pastas criadas com `tempfile`; nada fica na máquina.
- Formulário fictício `FORMULARIO` em `tests/test_prumo.py` (Loja da Ana); nenhum dado real.
- `tests/powershell.ps1` testa o módulo PowerShell no Windows.

## 3. Casos de teste

Os testes não levam o comentário `# CT-xxx`; a ligação fica nesta tabela.

| ID | Verifica | Teste (`tests/`) |
|---|---|---|
| CT-001 | RF-001, RF-009, RNF-009 | `test_prumo.py`: `test_todos_os_perfis`, `test_uml_completa`, `test_mermaid` |
| CT-002 | RF-002, RF-003, RN-005 | `test_prumo.py`: `test_detectar`, `test_mapear_nao_sobrescreve` |
| CT-003 | RF-006, RN-003 | `test_prumo.py`: `test_ids_sem_colisao_com_os_documentos`, `test_estrutura_invalida_nao_grava` |
| CT-004 | RF-007 | `test_prumo.py`: `test_catalogo_da_entrevista`, `test_perguntas_completam_o_formulario` |
| CT-005 | RF-008, RN-004 | `test_prumo.py`: `test_bloco_editado_recebe_so_itens_novos`, `test_documentos_gerados_em_todos_os_perfis` |
| CT-006 | RF-009, RN-002 | `test_prumo.py`: `test_definicoes_e_referencias`, `test_duplicado`, `test_detecta_excessos` |
| CT-007 | RF-010, RN-001 | `test_prumo.py`: `test_aprovacao_e_alteracao`, `test_shell_nao_contorna_documento_aprovado` |
| CT-008 | RF-012, RF-013 | `test_prumo.py`: `test_matriz_sem_heranca_pelo_caso_de_uso`, `test_contexto_compacto` |
| CT-009 | RF-015 | `test_prumo.py`: `test_atualizar_kit_preserva_arquivos_editados`, `test_condicoes_do_kit` |
| CT-010 | RF-016 | `test_prumo.py`: `test_exportar_agentes` |
| CT-011 | RF-017 | `test_prumo.py`: `test_execucao_com_duble`, `test_interrupcao_encerra_o_claude` |
| CT-012 | RF-018 | `test_prumo.py`: `test_guarda_comandos`, `test_guarda_arquivos`, `test_dados_sensiveis` |
| CT-013 | RF-019, RN-006 | `test_prumo.py`: `test_mudanca_significativa`, `test_revisao_desligada_e_loop` |
| CT-014 | RF-020, RF-021 | `test_prumo.py`: `test_orcamento`, `test_orcamento_separa_opcionais`, `test_horas` |
| CT-015 | RF-022 | `test_prumo.py`: `test_varredura` |
| CT-016 | RF-023 | `test_prumo.py`: `test_sincronizar`, `test_sincronizar_preserva_telas_escritas_a_mao` |
| CT-017 | RF-024, RN-007, RNF-004 | `test_interface.py`: `test_estatico_exige_token`, `test_salvar_recusa_fora_da_area`; `test_prumo.py`: `test_servidor` |
| CT-018 | RF-025, RNF-007 | `test_i18n.py` (todos) |
| CT-019 | RNF-002 | `test_privacidade.py` (todos) |
| CT-020 | RNF-006 | `test_interface.py`: `test_contraste_e_daltonismo` |

## 4. Homologação

Não se aplica: sem cliente. Uma mudança entra na `main` por PR com o CI verde.
