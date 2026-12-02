"""Importação de um anúncio de projeto (99Freelas, Workana ou texto do cliente) para o formulário de especificação.

Fluxo (`prumo importar` e o botão "Importar anúncio" da interface):

1. Extrai do texto um "extrato" com a forma abaixo, de um destes jeitos:
   - **Claude Code** (`claude -p`, sem ferramentas, saída em JSON), quando o CLI está instalado;
   - **heurística local** (rótulos do anúncio, valores em R$, prazos, marcadores e palavras-chave), quando o CLI
     não está disponível, falha ou o usuário pede `--sem-claude`. Funciona offline e não gasta tokens.
2. Aplica o extrato ao formulário (especificacao.prumo.json) **só onde está vazio**: nada já preenchido é trocado.
   Respostas a perguntas da entrevista (templates/catalogos/entrevista.json) passam pelas mesmas ações do catálogo,
   então "tem pagamento por Pix" acrescenta a integração e a funcionalidade como na entrevista guiada.
3. Devolve o que mudou e as perguntas que faltam: as perguntas ao cliente (vão para o briefing, seção 9) e as perguntas
   da entrevista ainda pendentes, que completam o formulário.

Forma do extrato (a mesma para o Claude e para a heurística):
    {"campos": {"negocio.contexto": "...", ...},      # textos simples, só os de CAMPOS
     "listas": {"funcionalidades": [{"acao": "..."}], ...},  # só as de LISTAS_ACEITAS
     "respostas": {"pagamento": "pix", ...},            # id da pergunta da entrevista -> resposta
     "perguntas": [{"pergunta": "...", "bloqueia": true, "impacta": "..."}]}
"""

import json
import re
import subprocess
import sys

from . import claude, entrevista, formulario
from .util import ErroPrumo, gravar

ANUNCIO = ".prumo/anuncio.txt"  # cópia do texto importado, para consulta
LIMITE_TEXTO = 30_000  # caracteres aceitos (um anúncio tem bem menos)
TEMPO_CLAUDE = 240  # segundos

# Campos de texto que a importação pode preencher (sempre só se estiverem vazios).
CAMPOS = ("negocio.contexto", "negocio.problema.problema", "negocio.problema.afeta", "negocio.problema.impacto",
          "negocio.problema.solucao", "negocio.proposito", "restricoes.prazo", "restricoes.orcamento_cliente",
          "restricoes.tecnologia", "restricoes.legal", "contato.nome")
# Listas que a importação pode completar (itens repetidos são ignorados).
LISTAS_ACEITAS = ("negocio.objetivos", "negocio.referencias", "atores", "funcionalidades", "regras", "fora_do_escopo",
                  "glossario", "entidades")
# Tipos de pergunta da entrevista que o extrato pode responder (os textos e listas vêm por CAMPOS e LISTAS_ACEITAS).
TIPOS_RESPOSTA = ("sim-nao", "escolha", "multipla", "numero")
ORIGEM = {"pt-BR": "Anúncio", "en": "Job post"}  # coluna Origem das funcionalidades, no idioma do projeto
# ferramentas que o Claude não pode usar na leitura do anúncio (ele só responde texto)
VEDADAS = "Bash,Edit,Write,MultiEdit,NotebookEdit,WebFetch,WebSearch,Task"


# ---------------------------------------------------------------- heurística local

# Rótulos comuns em anúncios (99Freelas, Workana e parecidos) -> destino no extrato.
ROTULOS = {
    "orcamento": r"or[çc]amento|valor|budget|investimento",
    "prazo": r"prazo(?: de entrega)?|entrega|deadline",
    "tecnologia": r"habilidades(?: desejadas)?|tecnologias?|skills|stack",
    "descricao": r"descri[çc][ãa]o(?: do projeto)?|detalhes|sobre o projeto",
    "titulo": r"t[íi]tulo|projeto",
    "cliente": r"cliente|contratante",
}
# Linhas de metadados do site, que não dizem nada do projeto.
RUIDO = re.compile(r"^(categoria|subcategoria|n[íi]vel de experi[êe]ncia|publicado|tempo restante|propostas|interessados|"
                   r"avalia[çc][ãa]o|projetos? (?:conclu[íi]dos|publicados)|membro desde|visualiza[çc][õo]es|"
                   r"fazer uma proposta|enviar proposta|compartilhar|denunciar|data de publica[çc][ãa]o)\b", re.I)
RE_ROTULO = re.compile(r"^\s*([A-Za-zÀ-ú ]{3,40}?)\s*:\s*(.*)$")
RE_DINHEIRO = re.compile(r"(?:R\$|US\$|\$)\s*\d[\d.,]*(?:\s*(?:a|-|–|até)\s*(?:R\$|US\$|\$)?\s*\d[\d.,]*)?", re.I)
RE_PRAZO = re.compile(r"\b(?:em|at[ée]|prazo de|dentro de)\s+(\d+\s*(?:dias?|semanas?|m[êe]s(?:es)?))\b", re.I)
RE_MARCADOR = re.compile(r"^\s*(?:[-•*▪●–]|\d{1,2}[.)])\s+(.+)$")

# Palavras-chave -> resposta da pergunta da entrevista (só respostas sem ambiguidade).
SINAIS = (
    ("tem-login", "sim", r"\blogin\b|\bsenha\b|\bentrar na conta\b|\b[áa]rea (?:do|de) (?:cliente|membros|usu[áa]rio)"),
    ("painel-admin", "sim", r"painel (?:administrativo|de administra[çc][ãa]o|admin)|\bdashboard admin|\bcms\b"),
    ("relatorios", "sim", r"relat[óo]rios?|dashboard|gr[áa]ficos?|indicadores"),
    ("exportar", "sim", r"exportar|planilha|excel|\bcsv\b"),
    ("emails", "sim", r"e-?mails? (?:autom[áa]tic|de confirma|de aviso|de notifica)|notifica[çc][õo]es? por e-?mail"),
    ("whatsapp", "api", r"api (?:do |oficial do )?whats|whatsapp business api|integra[çc][ãa]o com (?:o )?whatsapp|"
                        r"disparo.{0,20}whatsapp|chatbot.{0,20}whatsapp"),
    ("pagamento", "ambos", r"(?=.*\bpix\b)(?=.*\bcart[ãa]o)"),
    ("pagamento", "pix", r"\bpix\b"),
    ("pagamento", "cartao", r"cart[ãa]o de cr[ée]dito|stripe|mercado ?pago|pagseguro|checkout|gateway de pagamento"),
    ("arquivos", "sim", r"upload|anexa|enviar (?:fotos|imagens|arquivos|documentos)"),
    ("dados-pessoais", "sim", r"\bcpf\b|\blgpd\b|dados pessoais|cadastro de (?:clientes|pacientes|alunos)"),
    ("celular", "sim", r"celular|responsiv|mobile|smartphone"),
    ("acessibilidade", "sim", r"acessibilidade|leitor de tela|\bwcag\b"),
    ("google", "sim", r"\bseo\b|google|mecanismos de busca"),
    ("idiomas", "sim", r"multil[íi]ngue|bil[íi]ngue|mais de um idioma|vers[ãa]o em (?:ingl[êe]s|espanhol)"),
    ("offline", "sim", r"offline|sem internet|sem conex[ãa]o"),
    ("backup", "sim", r"\bbackup\b|c[óo]pia de seguran[çc]a"),
)


def _rotulo(nome):
    nome = nome.strip()
    for chave, padrao in ROTULOS.items():
        if re.fullmatch(padrao, nome, re.I):
            return chave
    return None


def _origem(idioma):
    return ORIGEM["en"] if str(idioma or "").lower().startswith("en") else ORIGEM["pt-BR"]


def extrair_heuristica(texto, idioma="pt-BR"):
    """Extrato a partir do texto, sem IA: rótulos conhecidos, valores, prazos, marcadores e palavras-chave."""
    linhas = [l.rstrip() for l in texto.replace("\r\n", "\n").split("\n")]
    rotulos, corpo = {}, []
    titulo = ""
    atual = None  # rótulo cujo valor continua nas linhas seguintes (ex.: "Descrição:" e o texto embaixo)
    for linha in linhas:
        limpa = linha.strip()
        if not limpa:
            if atual != "descricao":
                atual = None
            corpo.append("")
            continue
        if RUIDO.match(limpa):
            atual = None
            continue
        m = RE_ROTULO.match(limpa)
        chave = _rotulo(m.group(1)) if m else None
        if chave:
            atual = chave
            if m.group(2).strip():
                rotulos.setdefault(chave, []).append(m.group(2).strip())
            continue
        if not titulo and not corpo and len(limpa) <= 150 and not limpa.endswith((".", ":")):
            titulo = limpa  # primeira linha curta: o título do anúncio
            continue
        if atual and atual != "descricao":
            rotulos.setdefault(atual, []).append(limpa)
        else:
            corpo.append(limpa)
    # contexto = a prosa; os itens de lista viram funcionalidades logo abaixo
    descricao = "\n".join(l for l in corpo if not RE_MARCADOR.match(l)).strip()
    descricao = re.sub(r"\n{3,}", "\n\n", descricao)
    titulo = titulo or " ".join(rotulos.get("titulo", []))
    tudo = "\n".join([titulo] + corpo)  # inclui os itens de lista (o contexto não os tem)

    campos = {}
    if descricao:
        campos["negocio.contexto"] = descricao[:3000]
    if titulo:
        campos["negocio.proposito"] = titulo
    orcamento = " ".join(rotulos.get("orcamento", [])) or ", ".join(dict.fromkeys(RE_DINHEIRO.findall(tudo)))
    if orcamento:
        campos["restricoes.orcamento_cliente"] = orcamento
    prazo = " ".join(rotulos.get("prazo", [])) or ", ".join(dict.fromkeys(RE_PRAZO.findall(tudo)))
    if prazo:
        campos["restricoes.prazo"] = prazo
    if rotulos.get("tecnologia"):
        campos["restricoes.tecnologia"] = ", ".join(rotulos["tecnologia"])
    if rotulos.get("cliente"):
        campos["contato.nome"] = rotulos["cliente"][0]

    # Itens de lista no texto viram funcionalidades (o freelancer revisa no passo Funcionalidades).
    funcs = []
    for linha in corpo:
        m = RE_MARCADOR.match(linha)
        if m and 3 <= len(m.group(1)) <= 200:
            funcs.append({"acao": m.group(1).rstrip(" .;"), "origem": _origem(idioma)})

    respostas = {}
    for ident, valor, padrao in SINAIS:
        if ident not in respostas and re.search(padrao, tudo, re.I | re.S):
            respostas[ident] = valor
    return {"campos": campos, "listas": {"funcionalidades": funcs} if funcs else {}, "respostas": respostas,
            "perguntas": []}


# ---------------------------------------------------------------- Claude Code

def _perguntas_para_prompt(perguntas):
    linhas = []
    for q in perguntas:
        if q["tipo"] not in TIPOS_RESPOSTA:
            continue
        opcoes = "|".join(o["valor"] for o in q.get("opcoes", [])) or {"sim-nao": "sim|nao", "numero": "inteiro"}.get(
            q["tipo"], "")
        linhas.append(f"- {q['id']} ({opcoes}): {q['pergunta']}")
    return "\n".join(linhas)


def montar_prompt(texto, perguntas, idioma="pt-BR"):
    """Prompt curto: pede só o JSON do extrato, com fatos do anúncio e nada inventado."""
    lingua = "inglês" if str(idioma).lower().startswith("en") else "português do Brasil"
    return f"""Você extrai dados de um anúncio de projeto freelance (ex.: 99Freelas) para um formulário de especificação.
Não use ferramentas. Responda só com um objeto JSON, sem texto antes ou depois.

Regras:
- Use apenas fatos que o anúncio diz. Não invente números, públicos nem funções. Na dúvida, deixe de fora.
- Textos em {lingua}, curtos. Funcionalidades: uma ação por item, no infinitivo ("agendar um horário").
- "respostas": só responda as perguntas abaixo que o anúncio responde com clareza, usando um dos valores entre parênteses.
- "perguntas": de 3 a 10 perguntas ao cliente que faltam para orçar e especificar, específicas deste anúncio,
  sem repetir o que o anúncio já diz. "bloqueia": true quando sem a resposta não dá para fechar preço ou prazo.

Formato:
{{"campos": {{"negocio.contexto": "", "negocio.problema.problema": "", "negocio.problema.afeta": "",
  "negocio.problema.impacto": "", "negocio.problema.solucao": "", "negocio.proposito": "", "restricoes.prazo": "",
  "restricoes.orcamento_cliente": "", "restricoes.tecnologia": "", "restricoes.legal": "", "contato.nome": ""}},
 "listas": {{"negocio.objetivos": [{{"descricao": ""}}], "atores": [{{"nome": "", "tipo": "humano|sistema", "descricao": ""}}],
  "funcionalidades": [{{"acao": "", "ator": "", "prioridade": "Must|Should|Could"}}], "regras": [{{"regra": ""}}],
  "fora_do_escopo": [""], "negocio.referencias": [""], "glossario": [{{"termo": "", "definicao": ""}}],
  "entidades": [{{"nome": "", "descricao": ""}}]}},
 "respostas": {{"id-da-pergunta": "valor"}},
 "perguntas": [{{"pergunta": "", "bloqueia": false, "impacta": ""}}]}}
Omita campos e listas sem informação.

Perguntas da entrevista que você pode responder:
{_perguntas_para_prompt(perguntas)}

Anúncio:
<<<
{texto}
>>>"""


def _json_da_resposta(texto):
    """Primeiro objeto JSON do texto (o modelo às vezes cerca a resposta com ```json)."""
    inicio, fim = texto.find("{"), texto.rfind("}")
    if inicio < 0 or fim <= inicio:
        raise ErroPrumo("O Claude não devolveu JSON.")
    try:
        dados = json.loads(texto[inicio:fim + 1])
    except ValueError as e:
        raise ErroPrumo(f"O Claude devolveu um JSON inválido: {e}") from None
    if not isinstance(dados, dict):
        raise ErroPrumo("O Claude não devolveu um objeto JSON.")
    return dados


def extrair_claude(projeto, texto, perguntas):
    """Extrato feito pelo Claude Code (`claude -p`, uma resposta, sem ferramentas que mexem em arquivos)."""
    exe = claude.executavel_claude()
    base = [sys.executable, exe] if exe.lower().endswith(".py") else [exe]  # .py: dublê usado nos testes
    args = base + ["-p", "--output-format", "json", "--max-turns", "2", "--disallowedTools", VEDADAS]
    modelo = (projeto.config.get("claude") or {}).get("modelo")
    if modelo:
        args += ["--model", modelo]
    prompt = montar_prompt(texto, perguntas, projeto.idioma)
    try:
        r = subprocess.run(args, input=prompt.encode("utf-8"), capture_output=True, cwd=str(projeto.raiz),
                           timeout=TEMPO_CLAUDE, **claude._flags_processo())
    except subprocess.TimeoutExpired:
        raise ErroPrumo(f"O Claude não respondeu em {TEMPO_CLAUDE} s.") from None
    except OSError as e:
        raise ErroPrumo(f"Não foi possível abrir o Claude Code: {e}") from None
    saida = r.stdout.decode("utf-8", "replace").strip()
    try:
        envelope = json.loads(saida)
    except ValueError:
        envelope = None
    if not isinstance(envelope, dict):
        erro = (r.stderr.decode("utf-8", "replace") or saida).strip()[-300:]
        raise ErroPrumo(f"O Claude Code falhou (código {r.returncode}): {erro or 'sem saída'}")
    if envelope.get("is_error") or r.returncode:
        raise ErroPrumo(f"O Claude Code falhou: {str(envelope.get('result') or envelope.get('subtype'))[:300]}")
    return _json_da_resposta(str(envelope.get("result") or ""))


# ---------------------------------------------------------------- aplicação ao formulário

def _texto(valor):
    return valor.strip() if isinstance(valor, str) else ""


def _item(caminho, bruto, idioma="pt-BR"):
    """Item de lista limpo: só campos conhecidos; texto solto vira o campo principal."""
    lista = formulario.LISTAS.get(caminho)
    if lista is None:  # lista de textos
        return _texto(bruto) or None
    if isinstance(bruto, str):
        bruto = {lista.obrigatorio: bruto}
    if not isinstance(bruto, dict):
        return None
    item = {k: v.strip() for k, v in bruto.items()
            if k in lista.campos and k != "id" and k not in lista.listas and isinstance(v, str) and v.strip()}
    if not item.get(lista.obrigatorio):
        return None
    if caminho == "atores" and item.get("tipo") not in formulario.TIPOS_ATOR:
        item.pop("tipo", None)
    if caminho == "funcionalidades":
        if item.get("prioridade") not in formulario.PRIORIDADES:
            item.pop("prioridade", None)
        item.setdefault("origem", _origem(idioma))
    if caminho == "entidades":
        item.pop("campos", None), item.pop("relacoes", None)
    return item


def aplicar(dados, extrato, perfil="", perguntas=None, idioma="pt-BR"):
    """Aplica o extrato ao formulário (só onde está vazio). Devolve a lista do que mudou."""
    feitos = []
    for caminho, valor in (extrato.get("campos") or {}).items():
        valor = _texto(valor)
        if caminho in CAMPOS and valor and not formulario._preenchido(formulario._no(dados, caminho)):
            entrevista._definir(dados, caminho, valor, feitos)
    for caminho, itens in (extrato.get("listas") or {}).items():
        if caminho not in LISTAS_ACEITAS or not isinstance(itens, list):
            continue
        for bruto in itens:
            item = _item(caminho, bruto, idioma)
            if not item:
                continue
            if caminho in formulario.LISTAS:
                entrevista._acrescentar(dados, caminho, item, feitos)
            elif formulario._chave(item) not in {formulario._chave(v) for v in formulario._no(dados, caminho)}:
                entrevista._marcar(dados, caminho, item, feitos)
    # Respostas na ordem do catálogo e só enquanto a pergunta cabe (respeita as condições "se" da entrevista).
    respostas = extrato.get("respostas") or {}
    perguntas = perguntas or entrevista.carregar_perguntas()
    for q in perguntas:
        if q["id"] not in respostas or q["tipo"] not in TIPOS_RESPOSTA:
            continue
        if q["id"] not in {p["id"] for p in entrevista.pendentes(dados, perfil, perguntas)}:
            continue
        try:
            feitos += entrevista.aplicar(dados, q, entrevista.interpretar(q, respostas[q["id"]]))
        except ErroPrumo:
            continue  # resposta fora das opções: a pergunta fica pendente
    for bruto in extrato.get("perguntas") or []:
        if isinstance(bruto, str):
            bruto = {"pergunta": bruto}
        if not isinstance(bruto, dict) or not _texto(bruto.get("pergunta")):
            continue
        item = {"pergunta": _texto(bruto["pergunta"]), "bloqueia": bruto.get("bloqueia") is True}
        if _texto(bruto.get("impacta")):
            item["impacta"] = _texto(bruto["impacta"])
        entrevista._acrescentar(dados, "perguntas", item, feitos)
    return feitos


# ---------------------------------------------------------------- uso pelo projeto

def importar(projeto, texto, usar_claude=None):
    """Importa o anúncio para o formulário do projeto.

    usar_claude: True exige o Claude Code; False usa só a heurística; None (padrão) usa o Claude se estiver instalado
    e cai na heurística se ele faltar ou falhar.
    Devolve {'metodo', 'aviso', 'aplicado', 'ids_criados', 'perguntas_cliente', 'pendentes', 'problemas'}.
    """
    texto = (texto or "").strip()
    if not texto:
        raise ErroPrumo("Cole o texto do anúncio (ou informe o arquivo com --arquivo).")
    if len(texto) > LIMITE_TEXTO:
        raise ErroPrumo(f"Texto grande demais ({len(texto)} caracteres; o limite é {LIMITE_TEXTO}).")
    perfil = projeto.config.get("perfil", "")
    perguntas = entrevista.carregar_perguntas(projeto.idioma)
    metodo, aviso, extrato = "heuristica", "", None
    if usar_claude is not False:
        try:
            extrato = extrair_claude(projeto, texto, perguntas)
            metodo = "claude"
        except ErroPrumo as e:
            if usar_claude:
                raise
            aviso = f"{e} Usei a leitura local do texto (sem IA)."
    if extrato is None:
        extrato = extrair_heuristica(texto, projeto.idioma)
    gravar(projeto.raiz / ANUNCIO, texto + "\n")
    dados = formulario.carregar(projeto)[0]
    feitos = aplicar(dados, extrato, perfil, perguntas, projeto.idioma)
    r = formulario.salvar(projeto, dados)
    dados = formulario.carregar(projeto)[0]
    pend = entrevista.pendentes(dados, perfil, perguntas)
    return {"metodo": metodo, "aviso": aviso, "anuncio": ANUNCIO, "aplicado": feitos, "ids_criados": r["ids_criados"],
            "perguntas_cliente": [p for p in dados["perguntas"] if isinstance(p, dict)],
            "pendentes": [{"id": q["id"], "passo": q["passo"], "pergunta": q["pergunta"]} for q in pend],
            "problemas": r["problemas"]}


def texto_perguntas(r):
    """As perguntas em texto simples, numeradas, prontas para mandar ao cliente."""
    linhas = [p["pergunta"] for p in r["perguntas_cliente"]]
    # Pergunta da entrevista sem a instrução de preenchimento ("Um por linha."), que não serve ao cliente.
    curta = lambda t: t[:t.index("?") + 1] if "?" in t else t  # noqa: E731
    vistas = {formulario._chave(l) for l in linhas}
    # perguntas da entrevista, menos as comerciais (marcos, validade, garantia), que o freelancer decide
    linhas += [curta(q["pergunta"]) for q in r["pendentes"]
               if q["passo"] != "comercial" and formulario._chave(q["pergunta"]) not in vistas]
    return "\n".join(f"{n}. {l}" for n, l in enumerate(linhas, 1))
