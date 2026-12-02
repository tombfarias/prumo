"""Resumo curto para o cliente: o que será entregue, prazo e valor, em texto puro para colar numa proposta.

Lê os documentos que o `prumo gerar` (ou o Claude) preencheu e ignora tudo que ainda é lacuna:
- docs/10-proposta-comercial.md: solução (2), incluído (3.1), não incluído (3.3), entregáveis (4),
  cronograma (5), investimento e condições (6), garantia (8);
- docs/01-visao.md: propósito (1) e prazo das restrições (8), quando a proposta não tem;
- docs/orcamento.md: valor total, quando a proposta ainda não tem o total.

As seções são achadas pelo número do título ("## 3.", "### 3.1"), então funcionam nos modelos em
português e em inglês. O resultado vai para docs/resumo-cliente.txt (sem Markdown: sites de freelance
como o 99Freelas mostram o texto cru).
"""

import re

from .i18n import IDIOMAS, traduzir
from .util import LACUNA, ErroPrumo, gravar, ler

ARQUIVO = "resumo-cliente.txt"  # dentro de docs/
PROPOSTA = "10-proposta-comercial.md"
VISAO = "01-visao.md"
ORCAMENTO = "orcamento.md"

RE_TITULO = re.compile(r"^(#{2,3})\s+(\d+(?:\.\d+)?)\.?\s")  # "## 3. Escopo", "### 3.1 Incluído"
RE_COMENTARIO = re.compile(r"<!--.*?-->", re.S)  # inclui os marcadores prumo:gerado
RE_TRECHO_LACUNA = re.compile(r"[;,]?\s*\[(?:PREENCHER|FILL)\b[^\]]*\]")  # "; [PREENCHER: suporte]"


# ---------------------------------------------------------------- leitura dos documentos

def secoes(texto):
    """{número: corpo} das seções numeradas; o corpo de "3" não inclui o de "3.1"."""
    texto = RE_COMENTARIO.sub("", texto)
    resultado, atual = {}, None
    for linha in texto.splitlines():
        m = RE_TITULO.match(linha)
        if m:
            atual = m.group(2)
            resultado[atual] = []
        elif linha.startswith("#"):
            atual = None  # título sem número (ex.: "### Perguntas que podem mudar o valor")
        elif atual:
            resultado[atual].append(linha)
    return {k: "\n".join(v).strip() for k, v in resultado.items()}


def limpar(texto):
    """Tira a marcação Markdown de uma linha (negrito, código e links) e os trechos ainda em lacuna."""
    texto = RE_TRECHO_LACUNA.sub("", texto)
    texto = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", texto)
    return re.sub(r"\*\*|__|`", "", texto).strip()


def itens(corpo):
    """Itens de lista ("- x") preenchidos, sem a marcação; item que era só lacuna sai."""
    return [x for x in (limpar(l.strip()[2:]) for l in corpo.splitlines() if l.strip().startswith(("- ", "* ")))
            if _tem_texto(x)]


def _tem_texto(texto):
    return bool(re.search(r"\w{2}", texto)) and not LACUNA.search(texto)


def paragrafo(corpo):
    """Primeiro parágrafo de texto corrido preenchido (sem listas, tabelas nem lacunas)."""
    for bloco in re.split(r"\n\s*\n", corpo):
        bloco = bloco.strip()
        if bloco and not bloco.startswith(("|", "-", "*", "#")):
            texto = limpar(" ".join(bloco.split()))
            if _tem_texto(texto):
                return texto
    return ""


def tabela(corpo):
    """Linhas de dados de uma tabela Markdown: [[célula, ...], ...], sem o cabeçalho."""
    linhas = [l.strip() for l in corpo.splitlines() if l.strip().startswith("|")]
    celulas = [[limpar(c) for c in l.strip("|").split("|")] for l in linhas]
    return [c for c in celulas[2:] if c]  # pula o cabeçalho e a linha |---|


def _ler(projeto, nome):
    caminho = projeto.docs / nome
    return ler(caminho) if caminho.exists() else ""


# ---------------------------------------------------------------- montagem

def _rotulos(texto):
    """O rótulo em todos os idiomas, em minúsculas (o documento pode estar em qualquer um)."""
    return {traduzir(texto, i).lower() for i in IDIOMAS}


def _prazo_visao(visao):
    """Prazo das restrições do documento de visão ("- **Prazo:** até março")."""
    rotulos = _rotulos("Prazo")
    for item in itens(secoes(visao).get("8", "")):
        rotulo, _, valor = item.partition(":")
        if rotulo.strip().lower() in rotulos and valor.strip():
            return valor.strip()
    return ""


def _marcos(proposta):
    """Cronograma da proposta: [(marco, entregas, prazo, pagamento)], só as linhas com entregas."""
    marcos = []
    for c in tabela(secoes(proposta).get("5", "")):
        c = (c + ["", "", "", ""])[:4]
        if c[1] and not LACUNA.search(c[1]):
            marcos.append(tuple("" if LACUNA.search(x) else x for x in c))
    return marcos


def _valor(proposta, orcamento):
    """Total da seção 6 da proposta; se ainda for lacuna, o valor total de docs/orcamento.md."""
    for c in tabela(secoes(proposta).get("6", "")):
        if len(c) >= 2 and c[0].lower() in _rotulos("Total") and c[1] and not LACUNA.search(c[1]):
            return c[1]
    rotulos = _rotulos("Valor total")
    for l in orcamento.splitlines():
        c = [limpar(x) for x in l.strip().strip("|").split("|")]
        if len(c) >= 2 and c[0].lower() in rotulos:
            return c[1]
    return ""


def resumo_cliente(projeto, gravar_arquivo=True):
    """Monta o resumo e grava em docs/resumo-cliente.txt. Devolve o texto e o que faltou."""
    proposta, visao = _ler(projeto, PROPOSTA), _ler(projeto, VISAO)
    if not proposta and not visao:
        raise ErroPrumo("Gere a documentação antes (prumo gerar). Não encontrei: "
                        + ", ".join(f"docs/{x}" for x in (PROPOSTA, VISAO)))
    idioma = projeto.idioma
    t = lambda s: traduzir(s, idioma)  # só os rótulos; o conteúdo do cliente fica como está
    sp = secoes(proposta)

    solucao = paragrafo(sp.get("2", "")) or paragrafo(secoes(visao).get("1", ""))
    entregas = itens(sp.get("3.1", ""))
    entregaveis = itens(sp.get("4", ""))
    fora = itens(sp.get("3.3", ""))
    marcos = _marcos(proposta)
    prazo = next((m[2] for m in reversed(marcos) if m[2]), "") or _prazo_visao(visao)
    valor = _valor(proposta, _ler(projeto, ORCAMENTO))
    condicoes = next((limpar(l).partition(":")[2].strip() for l in sp.get("6", "").splitlines()
                      if l.strip().startswith("**") and ":" in l and not LACUNA.search(l)), "")
    garantia = paragrafo(sp.get("8", ""))

    partes = [projeto.config.get("projeto") or projeto.raiz.name]
    if solucao:
        partes += ["", solucao]
    if entregas or entregaveis:
        partes += ["", t("O que será entregue:")] + [f"- {x}" for x in entregas + entregaveis]
    if fora:
        partes += ["", t("Fora do escopo:") + " " + "; ".join(x.rstrip(".;") for x in fora) + "."]
    if marcos:
        partes += ["", t("Etapas:")]
        for marco, conteudo, data, pagamento in marcos:
            detalhes = ", ".join(x for x in (data, pagamento and t("pagamento") + " " + pagamento) if x)
            partes.append(f"- {marco}: {conteudo}" + (f" ({detalhes})" if detalhes else ""))
    # fechamento: prazo, valor e garantia juntos, uma linha cada
    fechamento = [t("Prazo:") + " " + prazo if prazo else "",
                  t("Investimento:") + " " + valor + (f" ({condicoes})" if condicoes else "") if valor else "",
                  t("Garantia:") + " " + garantia if garantia else ""]
    fechamento = [x for x in fechamento if x]
    if fechamento:
        partes += [""] + fechamento
    texto = "\n".join(partes).strip() + "\n"

    faltando = [nome for nome, ok in (("entregável", entregas), ("prazo", prazo)) if not ok]
    destino = projeto.docs / ARQUIVO
    if gravar_arquivo:
        gravar(destino, texto)
    return {"texto": texto, "arquivo": projeto.rel(destino) if gravar_arquivo else None, "faltando": faltando,
            "caracteres": len(texto)}
