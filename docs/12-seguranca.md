# Segurança — Prumo

<!--
Documento vivo. Atualizado a cada mudança significativa pela skill `revisar-seguranca`
(o hook do Prumo pede a revisão automaticamente). Achados usam IDs SEG-xxx.
e citam a história ou o caso de uso afetado, para entrar na rastreabilidade.
Gravidade: Crítica, Alta, Média, Baixa. Status: aberto, em correção, corrigido, aceito (risco assumido).
-->

## 1. Superfície de ataque

<!-- prumo:gerado:superficie h=c5846958 -->
| Ponto de entrada | Exposição | Autenticação | Dados tratados |
|---|---|---|---|
| Servidor da interface (`prumo_cli/servidor.py`) | 127.0.0.1 | Token aleatório por sessão (`X-Prumo-Token`) | Documentos e configuração do projeto |
| Hooks do Claude Code (`templates/agentes/claude/hooks/`) | Entrada padrão, na máquina do usuário | — (chamados pelo Claude Code) | Comandos e caminhos que o Claude vai usar |
| CLI (`prumo_cli/cli.py`) | Terminal local | Usuário do sistema | Arquivos do projeto |
| API do Figma (`prumo_cli/figma.py`) | Internet, saída | Token pessoal do Figma em variável de ambiente | Nomes e imagens das telas |
| Guarda de privacidade (`.githooks/privacidade.py`) | Hooks do git e CI | — | Conteúdo dos commits |
<!-- prumo:gerado:fim -->

## 2. Ameaças e controles

<!-- Use STRIDE como roteiro: falsificação de identidade, adulteração, repúdio, vazamento de informação,
negação de serviço, elevação de privilégio. -->

<!-- prumo:gerado:ameacas h=5f288cc4 -->
| Ameaça | Onde | Controle adotado | Verificado em |
|---|---|---|---|
| Outra página do navegador chama o servidor local (CSRF) | `servidor.py` | Token na página e em toda chamada; só 127.0.0.1 | CT-017 |
| Comando arbitrário pela interface | `servidor.py` | Lista `PERMITIDOS`; a CLI roda sem shell | CT-017 |
| Escrita fora do projeto pela interface | `servidor.py` | Caminho resolvido e conferido dentro da área do projeto | CT-017 |
| Corpo enorme trava o servidor | `servidor.py` | Limite de 2 MB (413) e descarte limitado | CT-017 |
| Claude lê `.env` ou apaga arquivos | hooks `guarda_comandos.py`, `guarda_arquivos.py` | Bloqueio com código 2 e motivo em stderr | CT-012 |
| Segredo ou dado de cliente escrito na documentação | hook `guarda_arquivos.py` | Detecção de padrões de segredo antes de gravar | CT-012 |
| Dado pessoal do autor publicado no GitHub | `.githooks/privacidade.py` | Bloqueio no commit, no push, no hook do Claude e no CI | CT-019 |
<!-- prumo:gerado:fim -->

## 3. Checklist base

O Prumo não tem login, banco nem servidor público; do OWASP Top 10 valem:

- [x] Controle de acesso: token por sessão em toda rota do servidor local (A01)
- [x] Injeção: a CLI é chamada com lista de argumentos, sem shell (A03)
- [x] Configuração segura: servidor só em 127.0.0.1 (A05)
- [x] Dependências: nenhuma além da biblioteca padrão (A06)
- [x] Segredos fora do código: token do Figma só em variável de ambiente (A08)

## 4. Achados

Nenhum achado aberto. Achados futuros entram aqui como SEG-xxx.

## 5. Histórico de revisões

| Data | Escopo revisado | Ferramentas | Achados |
|---|---|---|---|
| 01/12/2026 | Mapeamento do código existente | Leitura de `servidor.py`, hooks e `privacidade.py` | Nenhum |
