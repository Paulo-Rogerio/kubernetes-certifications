#!/usr/bin/env python3
"""Traduz os Markdown em inglês das pastas configuradas para pt-BR.

As pastas vêm da variável FOLDERS_TRANSLATE (lista JSON) e a chave do DeepL de
DEEPL_AUTH_KEY. Comandos, YAML e resultados nunca são enviados ao tradutor: o
classificador separa cada arquivo em partes literais, copiadas como estão, e
unidades traduzíveis.

Execução: uv run scripts/translate_markdown.py [--file ARQUIVO] [--dry-run]

Códigos de saída: 0 sucesso, 1 erro (nada é gravado), 3 cota esgotada ou
serviço indisponível (somente o cache é gravado).
"""

import argparse
import functools
import hashlib
import json
import os
import posixpath
import re
import subprocess
import sys
import textwrap
import time
import unicodedata
import xml.etree.ElementTree as ET
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from xml.sax.saxutils import escape

TARGET_LANG = "PT-BR"
OUTPUT_SUFFIX = ".pt-BR.md"
MANIFEST_PATH = ".translation/manifest.json"
CACHE_PATH = ".translation/cache.json"
TERMS_PATH = "scripts/translation-terms.txt"
OVERRIDES_PATH = "scripts/translation-overrides.json"
EXIT_ERROR = 1
EXIT_INCOMPLETE = 3


class TranslationError(Exception):
    """Erro que interrompe a execução sem publicar nada."""


class QuotaExceeded(Exception):
    """A cota do serviço de tradução acabou."""


class ServiceUnavailable(Exception):
    """O serviço de tradução falhou; o que já foi traduzido é aproveitado."""


# --------------------------------------------------------------------------
# Seleção de arquivos
# --------------------------------------------------------------------------


def read_folders(value):
    if not value:
        raise TranslationError("a variável FOLDERS_TRANSLATE não está definida")
    try:
        folders = json.loads(value)
    except json.JSONDecodeError as error:
        raise TranslationError(f"FOLDERS_TRANSLATE não é uma lista JSON: {error}")
    if (
        not isinstance(folders, list)
        or not folders
        or not all(isinstance(folder, str) and folder for folder in folders)
    ):
        raise TranslationError("FOLDERS_TRANSLATE deve ser uma lista JSON de pastas")
    return folders


def output_path(source):
    stem = source[: -len(".md")]
    if stem.endswith(".en"):
        stem = stem[: -len(".en")]
    return stem + OUTPUT_SUFFIX


def find_sources(root, folders):
    """Devolve {original: destino}, com caminhos relativos à raiz."""
    root = Path(root).resolve()
    sources = {}
    for folder in folders:
        base = (root / folder).resolve()
        if not base.is_dir() or not base.is_relative_to(root):
            raise TranslationError(f"pasta não encontrada no repositório: {folder}")
        for path in base.rglob("*.md"):
            if not path.name.endswith(OUTPUT_SUFFIX):
                source = path.relative_to(root).as_posix()
                sources[source] = output_path(source)

    by_output = {}
    for source, output in sorted(sources.items()):
        if output in by_output:
            raise TranslationError(
                f"{by_output[output]} e {source} geram o mesmo arquivo {output}"
            )
        by_output[output] = source
    return dict(sorted(sources.items()))


# --------------------------------------------------------------------------
# Classificação: partes literais e unidades traduzíveis
# --------------------------------------------------------------------------

MARKDOWN, COMMENT, BULLET, TEXT = "markdown", "comment", "bullet", "text"


@dataclass
class Unit:
    """Trecho traduzível. `raw` é o original exato, usado sem tradução."""

    kind: str
    text: str
    raw: str
    prefix: str = ""
    suffix: str = ""
    width: int = 0
    lines: int = 1
    context: str = ""

    def render(self, translated):
        if self.lines > 1 and self.kind != MARKDOWN:
            return textwrap.fill(
                translated,
                width=max(self.width, 80),
                initial_indent=self.prefix,
                subsequent_indent=continuation(self.prefix),
                break_long_words=False,
                break_on_hyphens=False,
            ) + self.suffix
        return self.prefix + translated + self.suffix


FENCE = re.compile(r"^\s*(`{3,}|~{3,})\s*(.*?)\s*$")
HEADING = re.compile(r"^(#{1,6}\s+)(.*?)(\s*)$")
HEREDOC = re.compile(r"(?<!<)<<-?\s*[\"']?([A-Za-z_]\w*)")
# Emoji, numeração e símbolos antes do texto ficam no prefixo.
LEADING = r"(?:[^\w\s\[\](){}<>*`\"'$!/~\\|&#.-]+\s*)*(?:\d+(?:\.\d+)*[.)]+\s+)?"
MD_PREFIX = re.compile(
    r"^(\s*(?:>\s?)*\s*(?:[-*+]\s+(?:\[[ xX]\]\s+)?|\d+[.)]\s+)?" + LEADING + ")"
)
COMMENT_PREFIX = re.compile(r"^(\s*#+\s*(?:[-*•]\s+|\d+[.)]\s+)?)")
BULLET_PREFIX = re.compile(r"^(\s*[•👉]\s*)")
TEXT_PREFIX = re.compile(r"^(\s*(?:[-*•]\s+|\d+[.)]\s*|[a-z]\.(?=[A-Z]))?)")
BANNER = re.compile(r"^(\s*#\s*[=\-*+#]{3,}\s*)(.*?)(\s*[=\-*+#]{3,}\s*)$")
COMMAND_ARROW = re.compile(r"^(\S+ .*?\s=>\s+)(?=\S)")
# "filter – Eliminates nodes": o nome antes do travessão é um identificador.
BULLET_KEY = re.compile(r"^([a-z]\w*\s+[–—-]\s+)(?=[A-Z])")
KEY_ARROW = re.compile(r"^(\S+\s+(?:=>|->|→)\s+)(?=\S)")
# Linha que é só um link: item de menu.
MENU_ITEM = re.compile(r"^(\[" + LEADING + r")([^\[\]]+)(\]\([^()\s]+\)\s*)$")
TABLE_SEPARATOR = re.compile(r"^\s*\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?\s*$")

COMMANDS = frozenset(
    """alias apt apt-get apt-mark awk base64 bash cat cd chmod chown cilium cp
    crictl ctr curl cut date df diff dig docker echo etcdctl etcdutl export find
    git grep head helm hostname id ip iptables ipvsadm jobs journalctl jq
    k kill kind krew kubeadm kubectl kubelet kustomize ln ls lsblk minikube mkdir
    mount mv nc netstat nsenter nslookup openssl ping podman ps rm route scp sed
    seq service sh siege sleep sort source ss ssh stress sudo sysctl systemctl
    tail tar tcpdump tee telnet terraform top touch tr traceroute umount uname
    unset unzip vi vim watch wget xargs yq yum""".split()
)
STOPWORDS = frozenset(
    """the is are was were to of and that which it this these with by an you we
    can will be not but because when if in on as from your or for has have only
    use uses used""".split()
)


def looks_like_code(text):
    """Diz se o texto de uma linha parece comando, manifesto ou resultado."""
    text = text.strip()
    if not text:
        return True
    words = text.split()
    prose = sum(word.strip(".,:;()").lower() in STOPWORDS for word in words)
    first = words[0]

    if re.match(r"^(- )?[a-z][\w./-]*:(\s|$)", text) and prose < 2:
        return first not in ("e.g.:", "or:", "then:", "and:")
    if first.rstrip(":") in COMMANDS and prose < 2:
        return True
    if first in ("for", "if", "while", "until") and re.search(r"[;$\[]", text):
        return True
    if re.match(r"^(\$\s|\./|\.\./|/\w|~/|--?[A-Za-z]|[|{}\[<>&@\\])", text) and prose < 2:
        return not KEY_ARROW.match(text)
    if re.match(r"^[A-Za-z_][\w.-]*=\S", text) and prose < 2:
        return True
    if first[0].islower() and prose < 2 and (
        re.search(r"\s(\||&&|\|\|)\s|\\$|\s--[a-z]", text)
    ):
        return True
    # Colunas alinhadas: resultado de comando ou tabela em texto.
    if "=>" not in text and len(re.findall(r"\S\s{2,}(?=\S)", text)) >= 2:
        return True
    return False


def has_letters(text):
    return len(re.findall(r"[^\W\d_]", text)) >= 2


def continuation(prefix):
    """Prefixo das linhas seguintes: mantém '#' e troca o marcador por espaços."""
    match = re.match(r"^\s*#+", prefix)
    keep = match.group() if match else ""
    return keep + " " * (len(prefix) - len(keep))


def continues(unit, prefix, text):
    """Diz se `text` é a continuação da frase que está em `unit`."""
    return (
        unit.text[-1] not in ".:;!?|"
        and re.match(r"^[a-z(]", text) is not None
        and len(prefix) == len(unit.prefix)
        and prefix == continuation(unit.prefix)
    )


@dataclass
class Document:
    parts: list = field(default_factory=list)  # str (literal) ou Unit
    identifiers: set = field(default_factory=set)
    protected_comments: list = field(default_factory=list)
    unclosed_fence: bool = False

    @property
    def units(self):
        return [part for part in self.parts if isinstance(part, Unit)]

    def render(self, translate=lambda unit: None):
        output = []
        for part in self.parts:
            if isinstance(part, Unit):
                translated = translate(part)
                part = part.raw if translated is None else part.render(translated)
            output.append(part)
        return "".join(output)


class Parser:
    def __init__(self):
        self.doc = Document()
        self.heading = ""
        self.open_unit = None  # unidade que ainda pode receber continuação

    def literal(self, text):
        self.doc.parts.append(text)

    def unit(self, kind, prefix, text, suffix="", newline="", join=True):
        """Adiciona uma linha traduzível, unindo-a à anterior se for o caso."""
        body = text.rstrip()
        suffix = text[len(body):] + suffix
        if not has_letters(body):
            self.open_unit = None
            self.literal(prefix + body + suffix + newline)
            return
        previous = self.open_unit
        width = len(prefix + body)
        if join and previous and previous.kind == kind and continues(previous, prefix, body):
            newline_part = self.doc.parts.pop()
            previous.raw += previous.trailing + newline_part + prefix + body
            previous.text += " " + body
            previous.width = max(previous.width, width)
            previous.lines += 1
            previous.trailing = suffix
            self.literal(newline)
            return
        unit = Unit(kind, body, prefix + body + suffix, prefix, suffix, width,
                    context=self.heading)
        self.doc.parts.append(unit)
        self.literal(newline)
        # Espaços no fim de uma linha Markdown são quebra forçada: não unir.
        joinable = join and newline and not suffix
        unit.trailing = ""
        self.open_unit = unit if joinable else None

    def parse(self, source):
        fence = heredoc = None
        language = ""
        for line in source.splitlines(keepends=True):
            body = line.rstrip("\r\n")
            newline = line[len(body):]
            marker = FENCE.match(body)

            if fence is None and marker and "`" not in marker[2]:
                fence, language, heredoc = marker[1], marker[2].lower(), None
                self.break_with(line)
            elif fence is None:
                self.markdown_line(body, newline)
            elif marker and marker[1].startswith(fence) and not marker[2]:
                fence = None
                self.break_with(line)
            elif heredoc:
                self.code_literal(line)
                if body.strip() == heredoc:
                    heredoc = None
            else:
                self.block_line(body, newline, language)
                found = HEREDOC.search(body)
                if found and not body.lstrip().startswith("#"):
                    heredoc = found[1]
        self.doc.unclosed_fence = fence is not None
        return self.doc

    def break_with(self, line):
        self.open_unit = None
        self.literal(line)

    def code_literal(self, line):
        self.break_with(line)
        self.doc.identifiers.update(
            re.findall(r"(?<![\w.-])[A-Za-z]\w*(?:[-.]\w+)*-\w+(?:[-.]\w+)*", line)
        )

    def markdown_line(self, body, newline):
        heading = HEADING.match(body)
        if heading:
            prefix = heading[1]
            lead = re.match(LEADING, heading[2])[0]
            self.open_unit = None
            self.unit(MARKDOWN, prefix + lead, heading[2][len(lead):],
                      heading[3], newline, join=False)
            self.heading = heading[2]
        elif body.lstrip().startswith("|"):
            self.open_unit = None
            self.table_row(body, newline)
        elif re.match(r"^\s*((>\s?)*\[!\w+\]\s*$|<|!\[[^\]]*\]\([^)]*\)\s*$)", body):
            self.break_with(body + newline)
        else:
            prefix = MD_PREFIX.match(body)[1]
            text = body[len(prefix):]
            item = MENU_ITEM.match(text)
            if item:
                # Enviado sem o link, fica igual ao título: mesma tradução e um
                # único envio para os dois.
                self.open_unit = None
                self.unit(MARKDOWN, prefix + item[1], item[2], item[3], newline, join=False)
            else:
                self.unit(MARKDOWN, prefix, text, "", newline)

    def table_row(self, body, newline):
        if TABLE_SEPARATOR.match(body):
            self.literal(body + newline)
            return
        for piece in re.split(r"((?<!\\)\|)", body):
            stripped = piece.strip()
            if stripped in ("", "|"):
                self.literal(piece)
                continue
            start = piece.index(stripped)
            self.unit(MARKDOWN, piece[:start], stripped,
                      piece[start + len(stripped):], join=False)
        self.literal(newline)

    def block_line(self, body, newline, language):
        stripped = body.strip()
        if stripped.startswith("#"):
            self.comment_line(body, newline)
        elif BULLET_PREFIX.match(body):
            prefix = BULLET_PREFIX.match(body)[1]
            text = body[len(prefix):]
            key = BULLET_KEY.match(text)
            if key:
                prefix += key[1]
                text = text[len(key[1]):]
            if looks_like_code(text):
                self.code_literal(body + newline)
            else:
                self.unit(BULLET, prefix, text, "", newline)
        elif language == "text" and stripped and not looks_like_code(stripped):
            prefix = TEXT_PREFIX.match(body)[1]
            self.unit(TEXT, prefix, body[len(prefix):], "", newline)
        else:
            self.code_literal(body + newline)

    def comment_line(self, body, newline):
        banner = BANNER.match(body)
        if banner:
            self.open_unit = None
            self.unit(COMMENT, banner[1], banner[2], banner[3], newline, join=False)
            return
        prefix = COMMENT_PREFIX.match(body)[1]
        text = body[len(prefix):]
        if not has_letters(text):
            self.break_with(body + newline)
            return
        # "# comando => explicação": só a explicação é traduzida.
        command = COMMAND_ARROW.match(text)
        if command and looks_like_code(command[1].rsplit("=>", 1)[0]):
            explanation = text[len(command[1]):]
            if not looks_like_code(explanation):
                self.doc.identifiers.update(HYPHENATED.findall(command[1]))
                self.unit(COMMENT, prefix + command[1], explanation, "", newline, join=False)
                return
        # "# - chave: valor" é YAML; o hífen precisa entrar na análise.
        bare = body.strip().lstrip("#").strip()
        if text.startswith("!") or looks_like_code(bare) or looks_like_code(text):
            self.doc.protected_comments.append(body)
            self.code_literal(body + newline)
            return
        arrow = KEY_ARROW.match(text)
        if arrow:
            prefix += arrow[1]
            text = text[len(arrow[1]):]
        self.unit(COMMENT, prefix, text, "", newline)


def parse(source):
    return Parser().parse(source)


# --------------------------------------------------------------------------
# Proteção de elementos literais com tags XML
# --------------------------------------------------------------------------

PAIRS = (
    (re.compile(r"(?<!!)(\[)([^\[\]]+)(\]\([^()\s]+(?:\s+\"[^\"]*\")?\))")),
    (re.compile(r"(\*{2,3})(?=\S)((?:(?!\*\*).)+?)(?<=\S)(\1)")),
)
STRUCTURAL = (
    re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)"),
    re.compile(r"!\[[^\]]*\]\([^)]*\)"),
)
LITERALS = (
    # Comandos citados no meio de uma frase.
    re.compile(r"(?<=\()\s*(?:kubectl|k|kubeadm|helm|etcdctl) (?!and\b|or\b)[a-z][^()]*(?=\))"),
    re.compile(
        r"(?<![\w-])(?:kubectl|k|kubeadm|helm|etcdctl) (?:get|create|apply|delete|describe|run|"
        r"expose|edit|patch|logs|exec|scale|rollout|drain|cordon|uncordon) [\w./-]*\w"
    ),
    # Nome de campo entre aspas, como "Node Selector".
    re.compile(r"\"[A-Z]\w+(?: [A-Z]\w+)+\""),
    re.compile(r"https?://[^\s<>\"'`]*[^\s<>\"'`.,;:!?)\]*]"),
    re.compile(r"<[\w][\w ./:|-]*>"),
    re.compile(r"\$\([^)]*\)|\$\{[^}]*\}|\$\w+"),
    re.compile(r"(?<![\w.])(?:~|\.{1,2})?/[\w.<>{}$-]+(?:/[\w.<>{}$-]*)*(?<![.,])"),
    re.compile(r"(?<![\w-])--?[A-Za-z][\w-]*(?:=[^\s,;)]+)?"),
    re.compile(r"(?<![\w.])[\w][\w./-]*=[^\s,;)=>'\"][^\s,;)'\"]*(?<![.:])"),
    # Contém dígito e letra, ou partes unidas por ponto, dois-pontos ou "_".
    re.compile(
        r"(?<![\w.])(?=[\w./:-]*[A-Za-z])(?=[\w./:-]*\d)[\w][\w./:-]*\w"
        r"|(?<![\w.])(?!(?:e\.g|i\.e|a\.k)\b)[A-Za-z]\w+(?:[./:_-]\w+)*[.:_][a-z]\w+(?:[./:_-]\w+)*"
        r"|(?<![\w.])\.\w+(?:\.\w+)+"
    ),
    re.compile(r"(?<!\w)(['\"])[\w./:-]+\1(?!\w)"),
)

CAMEL_CASE = re.compile(r"(?<![\w-])(?:[A-Za-z]*[a-z][A-Z]\w*|[A-Z]{2,}[a-z]{2,}\w*)")
HYPHENATED = re.compile(r"(?<![\w-])[A-Za-z]\w*(?:[-.]\w+)*-\w+(?:[-.]\w+)*")
ENGLISH_HYPHEN = re.compile(
    r"^(non|on|pre|self|well|re|multi|high|low|read|real|long|short|built|one|two|"
    r"hard|fine|third|open|up|full|end|must)-|-(level|intensive|heavy|based|only|"
    r"in|time|side|specific|term|defined|managed|aware|friendly|related|wide|"
    r"running|like|driven|party|native|balancing|scoped|ready|free|grained)$",
    re.IGNORECASE,
)

# Blocos `text`: valores que o leitor precisa digitar, mas sem formato próprio.
NOT_A_NAME = (
    r"(?!(?:the|an?|this|that|these|same|default|each|any|every|to|of|and|or|but|"
    r"with|for|in|is|are|as|must|should|has|have|using|use|uses|own|other|new|"
    r"only|different|container|specific|following|like|named|called|test|target)\b)"
)
TEXT_VALUES = (
    re.compile(r"(?<=[\w)]: )[^\s,]+(?<![.])$"),
    re.compile(r"(?<=instance: ).+$"),
    re.compile(r"(?<=\bvalue )[A-Z][\w ]+?(?=[,.]|$)"),
    re.compile(r"(?i:(?<=\bcommand )|(?<=\bcommand: ))(?!to\b)[a-z].+?(?=\.?$| to )"),
    re.compile(r"\b(?:kubectl|helm|etcdctl|kubeadm) (?:[a-z]+ ).+?(?=\.?$| to )"),
    re.compile(r"(?<=\bname )" + NOT_A_NAME + r"[\w./-]*\w"),
    re.compile(r"\b" + NOT_A_NAME + r"[a-z][\w./-]*(?= (?:image|namespace|repository|chart)\b)"),
    re.compile(
        r"(?:(?<=\bnamespace )|(?<=\bimage )|(?<=\bStorageClass ))"
        + NOT_A_NAME + r"[a-z][\w./:-]*\w"
    ),
)
NAMED = re.compile(r"\b(?:named|called) ['\"]?([\w./-]*\w)")


def read_terms(path):
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    terms = [line.strip() for line in lines]
    return [term for term in terms if term and not term.startswith("#")]


def read_overrides(path):
    """Traduções fixas {texto em inglês: tradução}, com prioridade sobre o DeepL."""
    path = Path(path)
    if not path.exists():
        return {}
    try:
        overrides = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as error:
        raise TranslationError(f"{path.name} não é um JSON válido: {error}")
    if not isinstance(overrides, dict):
        raise TranslationError(f"{path.name} deve ser um objeto JSON")
    for source, target in overrides.items():
        if not isinstance(target, str) or not target.strip() or "\n" in target:
            raise TranslationError(f"{path.name}: tradução inválida para {source!r}")
    return overrides


def fixed_translation(overrides, text):
    """Procura o texto exato; aceita que ele esteja inteiro em negrito."""
    if text in overrides:
        return overrides[text]
    bold = re.fullmatch(r"(\*{2,3})(.+)\1", text)
    if bold and bold[2] in overrides:
        return bold[1] + overrides[bold[2]] + bold[1]
    return None


def terms_pattern(terms):
    if not terms:
        return None
    ordered = sorted(set(terms), key=lambda term: (-len(term), term))
    return re.compile(
        r"(?<![\w-])(?:" + "|".join(re.escape(term) for term in ordered) + r")s?(?![\w-])"
    )


@dataclass
class Payload:
    xml: str
    table: dict
    source: str
    required: tuple = ()  # palavras sem tag que não podem ser traduzidas

    @property
    def key(self):
        return hashlib.sha256(f"{TARGET_LANG}\0{self.xml}".encode()).hexdigest()


class Protector:
    def __init__(self, terms, identifiers=(), names=()):
        self.terms = terms_pattern(terms)
        self.identifiers = identifiers
        self.names = (
            re.compile(r"(?<![\w-])(?:" + "|".join(map(re.escape, sorted(names))) + r")(?![\w-])")
            if names else None
        )

    def literal_spans(self, text, kind, minimal=False):
        """Trechos literais, em ordem de prioridade.

        `minimal` deixa de fora as palavras que cabem em uma frase, como termos
        e nomes de recursos: é nelas que o DeepL às vezes cola outras letras.
        """
        if kind == TEXT:
            for match in NAMED.finditer(text):
                yield match.span(1)
            for pattern in TEXT_VALUES:
                for match in pattern.finditer(text):
                    if not ENGLISH_HYPHEN.search(match.group()):
                        yield match.span()
        for pattern in LITERALS:
            for match in pattern.finditer(text):
                yield match.span()
        if minimal:
            return
        for match in CAMEL_CASE.finditer(text):
            yield match.span()
        for match in HYPHENATED.finditer(text):
            word = match.group()
            english = ENGLISH_HYPHEN.search(word)
            if (word in self.identifiers and (kind == TEXT or not english)) or (
                kind == TEXT and not english
            ):
                yield match.span()
        for pattern in (self.names if kind == TEXT else None, self.terms):
            if pattern:
                for match in pattern.finditer(text):
                    yield match.span()

    def protect(self, text, kind=MARKDOWN, minimal=False):
        """Devolve o Payload, ou None se não sobra nada para traduzir."""
        taken = []

        def free(start, end):
            return start < end and all(end <= s or start >= e for s, e in taken)

        events = []  # (início, fim, tipo, id)
        table = {}

        def add(start, end, tag, identifier):
            taken.append((start, end))
            events.append((start, end, tag, identifier))

        for pattern in STRUCTURAL:
            for match in pattern.finditer(text):
                if free(*match.span()):
                    table[len(table)] = match.group()
                    add(*match.span(), "x", len(table) - 1)
        for pattern in PAIRS:
            for match in pattern.finditer(text):
                if free(*match.span(1)) and free(*match.span(3)):
                    table[len(table)] = (match[1], match[3])
                    add(*match.span(1), "open", len(table) - 1)
                    add(*match.span(3), "close", len(table) - 1)
        for start, end in self.literal_spans(text, kind, minimal):
            if free(start, end):
                table[len(table)] = text[start:end]
                add(start, end, "x", len(table) - 1)

        xml, remaining, position = [], [], 0
        for start, end, tag, identifier in sorted(events):
            remaining.append(text[position:start])
            xml.append(escape(text[position:start]))
            if tag == "x":
                xml.append(f'<x i="{identifier}">{escape(text[start:end])}</x>')
            else:
                xml.append(f'<g i="{identifier}">' if tag == "open" else "</g>")
            position = end
        remaining.append(text[position:])
        xml.append(escape(text[position:]))

        if not has_letters("".join(remaining)):
            return None
        required = tuple(CAMEL_CASE.findall("".join(remaining))) if minimal else ()
        payload = Payload("".join(xml), table, text, required)
        # Marcadores que se cruzam não formam XML válido: fica o original.
        return payload if restore(payload, payload.xml) == text else None


def join_literal(before, literal, after):
    """Remove letras do termo protegido que o DeepL repete fora da tag."""
    start = re.search(r"(?<![^\W_])[^\W\d_]{1,2}$", before)
    if start and literal.startswith(start[0]):
        before = before[: start.start()]
    end = re.match(r"[^\W\d_]{1,2}(?![^\W_])", after)
    if end and literal.endswith(end[0]):
        after = after[end.end():]
    return before, after


def is_glued(before, literal, after, source):
    """Diz se sobrou texto colado ao termo, como em "Podo" ou "clustere"."""
    if before[-1:].isalnum() and literal[0].isalnum() and before[-1] + literal not in source:
        return True
    if after[:1].isalnum() and literal[-1].isalnum() and literal + after[0] not in source:
        plural = re.match(r"s(?!\w)", after) and re.fullmatch(r"[A-Za-z ]+", literal)
        return not plural
    return False


def repeats(text):
    """Detecta tradução em laço: a mesma sequência de palavras várias vezes."""
    words = text.lower().split()
    counts = Counter(tuple(words[i:i + 3]) for i in range(len(words) - 2))
    return max(counts.values(), default=0)


def restore(payload, translated):
    """Troca as tags pelo conteúdo original. None se algo se perdeu."""
    try:
        root = ET.fromstring(f"<r>{translated}</r>")
    except ET.ParseError:
        return None
    seen = Counter()

    def walk(element):
        pieces = [element.text or ""]
        for child in element:
            try:
                identifier = int(child.get("i", ""))
                entry = payload.table[identifier]
            except (ValueError, KeyError):
                raise LookupError from None
            seen[identifier] += 1
            tail = child.tail or ""
            if child.tag == "x" and isinstance(entry, str):
                pieces[-1], tail = join_literal(pieces[-1], entry, tail)
                if is_glued(pieces[-1], entry, tail, payload.source):
                    raise LookupError
                pieces.append(entry)
            elif child.tag == "g" and isinstance(entry, tuple):
                inner = walk(child)
                core = inner.strip()
                if not core:
                    raise LookupError
                start = inner.index(core)
                pieces += [inner[:start], entry[0], core, entry[1],
                           inner[start + len(core):]]
            else:
                raise LookupError
            pieces.append(tail)
        return "".join(pieces)

    try:
        text = walk(root)
    except LookupError:
        return None
    if seen != Counter(dict.fromkeys(payload.table, 1)):
        return None
    if payload.source.count("|") != text.count("|"):
        return None
    # Crases e aspas curvas que não estavam no original.
    if "`" not in payload.source:
        text = text.replace("`", "")
    if not re.search("[“”]", payload.source):
        text = re.sub("[“”]", '"', text)
    text = re.sub(r"\s*\n\s*", " ", text).strip()
    if any(word not in text for word in payload.required):
        return None
    if repeats(text) > max(2, repeats(payload.source)):
        return None
    return text or None


# --------------------------------------------------------------------------
# Serviço de tradução
# --------------------------------------------------------------------------

MAX_TEXTS = 50
MAX_BYTES = 100 * 1024  # o limite do DeepL é 128 KiB por requisição
PAUSE = 0.5  # segundos entre requisições, para não ser limitado (429)
RETRY_WAITS = (15, 30, 60, 120)  # além das tentativas curtas da biblioteca


def deepl_translate(texts, context):
    """Único ponto que conhece o DeepL. Recebe e devolve XML."""
    auth_key = os.environ.get("DEEPL_AUTH_KEY")
    if not auth_key:
        raise TranslationError("a variável DEEPL_AUTH_KEY não está definida")
    try:
        import deepl
    except ImportError:
        raise TranslationError(
            "biblioteca deepl ausente: execute com `uv run scripts/translate_markdown.py`"
        )
    try:
        client = deepl_translate.client
    except AttributeError:
        client = deepl_translate.client = deepl.DeepLClient(auth_key)
    try:
        if not getattr(deepl_translate, "usage_logged", False):
            usage = client.get_usage().character
            print(f"DeepL: {usage.count} de {usage.limit} caracteres já usados")
            deepl_translate.usage_logged = True
        for wait in (*RETRY_WAITS, None):
            time.sleep(PAUSE)
            try:
                results = client.translate_text(
                    texts,
                    source_lang="EN",
                    target_lang=TARGET_LANG,
                    context=context or None,
                    preserve_formatting=True,
                    tag_handling="xml",
                    ignore_tags=["x"],
                )
                break
            except deepl.TooManyRequestsException:
                if wait is None:
                    raise
                print(f"DeepL sobrecarregado: nova tentativa em {wait} s", flush=True)
                time.sleep(wait)
    except deepl.QuotaExceededException as error:
        raise QuotaExceeded(str(error))
    except deepl.AuthorizationException as error:
        raise TranslationError(f"chave do DeepL recusada: {error}")
    except deepl.DeepLException as error:
        raise ServiceUnavailable(str(error))
    return [result.text for result in results]


def batches(payloads):
    """Agrupa por contexto, respeitando os limites de cada requisição."""
    groups = {}
    for payload, context in payloads:
        groups.setdefault(context, []).append(payload)
    for context, group in groups.items():
        batch, size = [], 0
        for payload in group:
            length = len(payload.xml.encode())
            if batch and (len(batch) == MAX_TEXTS or size + length > MAX_BYTES):
                yield context, batch
                batch, size = [], 0
            batch.append(payload)
            size += length
        yield context, batch


# --------------------------------------------------------------------------
# Links e âncoras
# --------------------------------------------------------------------------

LINK = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)|(\]\()([^()\s]+)")


def outside_fences(text):
    """Gera (linha, está_fora_de_bloco) para cada linha."""
    fence = None
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if fence is None and marker and "`" not in marker[2]:
            fence = marker[1]
            yield line, False
        elif fence and marker and marker[1].startswith(fence) and not marker[2]:
            fence = None
            yield line, False
        else:
            yield line, fence is None


def slugify(heading):
    heading = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading.strip()).lower()
    kept = [
        char for char in heading
        if char in " -" or unicodedata.category(char)[0] in "LMN"
        or unicodedata.category(char) == "Pc"
    ]
    return "".join(kept).replace(" ", "-")


@functools.lru_cache(maxsize=256)
def anchors(text):
    """Âncoras dos títulos, na ordem, com o sufixo do GitHub em repetidos."""
    result, seen = [], set()
    for line, outside in outside_fences(text):
        heading = HEADING.match(line.rstrip("\r\n")) if outside else None
        if heading:
            slug = base = slugify(heading[2])
            number = 0
            while slug in seen:
                number += 1
                slug = f"{base}-{number}"
            seen.add(slug)
            result.append(slug)
    return tuple(result)


def links(text):
    for line, outside in outside_fences(text):
        if outside:
            for match in LINK.finditer(line):
                if match[3]:
                    yield match[3]


class LinkResolver:
    """Converte links para caminhos do repositório, inclusive URLs do GitHub."""

    def __init__(self, repository=None):
        self.blob = (
            re.compile(
                r"^https://github\.com/" + re.escape(repository) + r"/blob/[^/]+/", re.IGNORECASE
            )
            if repository else None
        )

    def split(self, url, document):
        """Devolve (caminho, âncora), ou None se o link é externo."""
        path, _, anchor = url.partition("#")
        blob = self.blob.match(path) if self.blob else None
        if blob:
            return path[blob.end():], anchor
        if re.match(r"^([a-z][a-z0-9+.-]*:|//)", path, re.IGNORECASE):
            return None
        if not path:
            return document, anchor
        if path.startswith("/"):
            return path.lstrip("/"), anchor
        return posixpath.normpath(posixpath.join(posixpath.dirname(document), path)), anchor


def rewrite_links(text, source, sources, resolver, anchor_maps):
    def replace(match):
        url = match[3]
        target = resolver.split(url, source) if url else None
        if not target or target[0] not in sources:
            return match.group()
        path, hash_mark, _ = url.partition("#")
        if path:
            name = posixpath.basename(target[0])
            path = path[: -len(name)] + posixpath.basename(sources[target[0]])
        anchor = anchor_maps.get(target[0], {}).get(target[1], target[1])
        return match[2] + path + hash_mark + anchor

    return "".join(
        LINK.sub(replace, line) if outside else line
        for line, outside in outside_fences(text)
    )


# --------------------------------------------------------------------------
# Validação (não reutiliza o resultado do classificador na tradução)
# --------------------------------------------------------------------------


def structure(text):
    counts = Counter()
    rows = []
    for line, outside in outside_fences(text):
        if FENCE.match(line) and not outside:
            counts["blocos de código"] += 1
        elif outside and HEADING.match(line.rstrip("\r\n")):
            counts["títulos"] += 1
        elif outside and line.lstrip().startswith("|"):
            counts["linhas de tabela"] += 1
            rows.append(len(re.findall(r"(?<!\\)\|", line)))
    return counts, rows


def code_lines(text):
    """Linhas de blocos que não são `text`, comentário nem marcador."""
    result, language = [], ""
    for line, outside in outside_fences(text):
        if outside:
            continue
        marker = FENCE.match(line)
        if marker:
            language = marker[2].lower()
            result.append(line)
        elif language != "text" and not re.match(r"^\s*[#•👉]", line):
            result.append(line)
    return result


def validate_content(document, original, translated):
    errors = []
    before, after = structure(original), structure(translated)
    for name in ("títulos", "blocos de código", "linhas de tabela"):
        if before[0][name] != after[0][name]:
            errors.append(f"número de {name} mudou de {before[0][name]} para {after[0][name]}")
    if before[1] != after[1]:
        errors.append("número de colunas de tabela mudou")

    expected, found = code_lines(original), code_lines(translated)
    if expected != found:
        line = next((a for a, b in zip(expected, found) if a != b), "(linhas a mais ou a menos)")
        errors.append(f"comando ou resultado diferente do original: {line.strip()!r}")

    # Toda linha literal, inclusive comentários protegidos, aparece na ordem.
    output = iter(translated.splitlines(keepends=True))
    for part in document.parts:
        if isinstance(part, str) and part.strip(" |\r\n") and part.endswith("\n"):
            if part.lstrip().startswith("|"):
                continue
            if "](" in part:  # links são ajustados e validados à parte
                continue
            if not any(part == line for line in output):
                errors.append(f"linha protegida ausente ou alterada: {part.strip()!r}")
                break
    return errors


# --------------------------------------------------------------------------
# Execução
# --------------------------------------------------------------------------


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}


def write_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    content = json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True)
    path.write_text(content + "\n", encoding="utf-8")


def github_repository(root):
    """Repositório no formato dono/nome, para reconhecer URLs dele."""
    if os.environ.get("GITHUB_REPOSITORY"):
        return os.environ["GITHUB_REPOSITORY"]
    result = subprocess.run(
        ["git", "-C", str(root), "config", "--get", "remote.origin.url"],
        capture_output=True, text=True, check=False,
    )
    match = re.search(r"github\.com[:/]([^/]+/[^/\s]+?)(?:\.git)?\s*$", result.stdout)
    return match[1] if match else None


class Pipeline:
    def __init__(self, root, folders, translate=deepl_translate, repository=None,
                 terms_path=None, log=print):
        self.root = Path(root).resolve()
        self.sources = find_sources(self.root, folders)
        self.translate = translate
        self.log = log
        terms_path = Path(terms_path or self.root / TERMS_PATH)
        self.terms = read_terms(terms_path)
        overrides_path = self.root / OVERRIDES_PATH
        self.overrides = read_overrides(overrides_path)
        self.config_hash = sha256(
            Path(__file__).read_bytes() + terms_path.read_bytes()
            + (overrides_path.read_bytes() if overrides_path.exists() else b"")
        )
        self.resolver = LinkResolver(repository)
        self.manifest = read_json(self.root / MANIFEST_PATH)
        self.cache = read_json(self.root / CACHE_PATH)
        self.used_keys = set()
        self.warnings = []

    def warn(self, message):
        self.warnings.append(message)
        self.log(f"AVISO: {message}")

    def read(self, path):
        return (self.root / path).read_bytes().decode("utf-8")

    # -- o que precisa ser processado --------------------------------------

    def pending(self, only=None):
        if only is not None:
            if only not in self.sources:
                raise TranslationError(f"arquivo fora das pastas configuradas: {only}")
            return {only}
        changed = {
            source for source, output in self.sources.items()
            if not (self.root / output).exists()
            or self.manifest.get(source) != self.entry(source)
        }
        # Quem aponta para um arquivo que mudou pode ter âncoras desatualizadas.
        moved = changed | (set(self.manifest) - set(self.sources))
        for source in set(self.sources) - changed:
            targets = (self.resolver.split(url, source) for url in links(self.read(source)))
            if any(target and target[0] in moved for target in targets):
                changed.add(source)
        return changed

    def entry(self, source):
        return {
            "source": sha256((self.root / source).read_bytes()),
            "config": self.config_hash,
            "output": self.sources[source],
        }

    # -- tradução ----------------------------------------------------------

    def protect(self, document):
        names = {
            name for unit in document.units if unit.kind == TEXT
            for name in NAMED.findall(unit.text) if name.lower() not in STOPWORDS
        }
        protector = Protector(self.terms, document.identifiers, names)
        result = {}
        for unit in document.units:
            if fixed_translation(self.overrides, unit.text) is not None:
                result[id(unit)] = []
                continue
            payload = protector.protect(unit.text, unit.kind)
            # Segunda opção, com menos tags, para quando a primeira volta danificada.
            fallback = payload and protector.protect(unit.text, unit.kind, minimal=True)
            result[id(unit)] = [option for option in (payload, fallback) if option]
        return result

    def resolve(self, options):
        """Devolve (tradução íntegra, opção que ainda falta enviar)."""
        for payload in options:
            if payload.key not in self.cache:
                return None, payload
            text = restore(payload, self.cache[payload.key])
            if text is not None:
                return text, None
        return None, None

    def missing(self, documents, payloads):
        """Próxima opção a enviar de cada trecho sem tradução, sem repetição."""
        result = {}
        for source, document in documents.items():
            for unit in document.units:
                payload = self.resolve(payloads[source][id(unit)])[1]
                if payload:
                    result.setdefault(payload.key, (payload, unit.context))
        return list(result.values())

    def translate_missing(self, missing):
        """Guarda também as respostas danificadas, para não pagar por elas de novo."""
        for context, batch in batches(missing):
            results = self.translate([payload.xml for payload in batch], context)
            if len(results) != len(batch):
                raise TranslationError("o tradutor devolveu um número inesperado de trechos")
            for payload, result in zip(batch, results):
                self.cache[payload.key] = result

    def render(self, source, document, payloads):
        def translate(unit):
            fixed = fixed_translation(self.overrides, unit.text)
            if fixed is not None:
                return fixed
            options = payloads[id(unit)]
            text = self.resolve(options)[0]
            if options and text is None:
                self.warn(f"{source}: trecho mantido em inglês: {unit.text!r}")
            return text

        return document.render(translate)

    # -- links -------------------------------------------------------------

    def anchor_map(self, source, translated):
        """{âncora original: âncora traduzida}, pela posição do título."""
        before, after = anchors(self.read(source)), anchors(translated)
        return dict(zip(before, after)) if len(before) == len(after) else {}

    def anchor_maps(self, rendered):
        maps = {}
        for source, output in self.sources.items():
            if source in rendered:
                maps[source] = self.anchor_map(source, rendered[source])
            elif (self.root / output).exists():
                maps[source] = self.anchor_map(source, self.read(output))
        return maps

    def link_problem(self, url, document, outputs, removed=()):
        """Descreve o problema de um link interno, ou None se está correto."""
        target = self.resolver.split(url, document)
        if target is None:
            return None
        path, anchor = target
        if path in outputs:
            text = outputs[path]
        elif path in removed or not (self.root / path).exists():
            return "arquivo inexistente"
        elif not path.endswith(".md"):
            return None
        else:
            text = self.read(path)
        if anchor and anchor not in anchors(text):
            return "âncora inexistente"
        return None

    def validate(self, documents, outputs, removed, only):
        errors = []
        for source, document in documents.items():
            original, output = self.read(source), self.sources[source]
            translated = outputs[output]
            errors += [f"{output}: {e}" for e in validate_content(document, original, translated)]
            before, after = list(links(original)), list(links(translated))
            if len(before) != len(after):
                errors.append(f"{output}: número de links mudou")
                continue
            for old, new in zip(before, after):
                problem = self.link_problem(old, source, {})
                if problem:
                    self.warn(f"{source}: link já quebrado no original ({problem}): {old}")
                    continue
                problem = self.link_problem(new, output, outputs, removed)
                target = self.resolver.split(old, source)
                if problem and only and target and target[0] != source:
                    self.warn(f"{output}: link ainda sem tradução: {new}")
                elif problem:
                    errors.append(f"{output}: {problem}: {new}")

        readme = self.root / "README.md"
        if readme.exists():
            for url in links(self.read("README.md")):
                target = self.resolver.split(url, "README.md")
                if not target or not target[0].endswith(OUTPUT_SUFFIX):
                    continue
                if target[0] in outputs:
                    continue
                if target[0] in removed or not (self.root / target[0]).exists():
                    message = f"README.md: link para arquivo inexistente: {target[0]}"
                    # Ao traduzir um só arquivo, os demais podem não existir ainda.
                    self.warn(message) if only else errors.append(message)
        return errors

    # -- orquestração ------------------------------------------------------

    def orphans(self):
        """Traduções geradas por esta pipeline cujo original não existe mais."""
        in_use = set(self.sources.values())
        return {
            source: entry["output"] for source, entry in self.manifest.items()
            if not (self.root / source).exists()
        }, in_use

    def run(self, only=None, dry_run=False):
        orphans, in_use = ({}, set()) if only else self.orphans()
        removed = {output for output in orphans.values() if output not in in_use}
        pending = sorted(self.pending(only))
        documents = {source: parse(self.read(source)) for source in pending}
        for source, document in documents.items():
            if document.unclosed_fence:
                self.warn(f"{source}: bloco de código sem fechamento")
        payloads = {source: self.protect(document) for source, document in documents.items()}
        missing = self.missing(documents, payloads)
        characters = sum(len(payload.source) for payload, _ in missing)
        self.log(
            f"{len(pending)} arquivo(s) a processar, {len(missing)} trecho(s) novo(s), "
            f"{characters} caracteres a enviar"
        )
        if dry_run:
            return 0

        try:
            while missing:
                self.translate_missing(missing)
                missing = self.missing(documents, payloads)
                if missing:
                    self.log(f"{len(missing)} trecho(s) danificado(s): nova tentativa")
        except (QuotaExceeded, ServiceUnavailable) as error:
            if self.cache:
                write_json(self.root / CACHE_PATH, self.cache)
            reason = ("cota do DeepL esgotada" if isinstance(error, QuotaExceeded)
                      else "falha no DeepL")
            self.log(
                f"ERRO: {reason} ({error}). Nenhuma tradução foi gravada; os trechos já "
                "traduzidos ficaram no cache e a próxima execução continua daí."
            )
            return EXIT_INCOMPLETE

        rendered = {
            source: self.render(source, document, payloads[source])
            for source, document in documents.items()
        }
        maps = self.anchor_maps(rendered)
        outputs = {
            self.sources[source]: rewrite_links(
                text, source, self.sources, self.resolver, maps)
            for source, text in rendered.items()
        }

        errors = self.validate(documents, outputs, removed, only)
        if errors:
            for error in errors:
                self.log(f"ERRO: {error}")
            self.log("Validação falhou: nada foi gravado.")
            return EXIT_ERROR

        self.save(pending, outputs, orphans, removed, prune=not only)
        self.log(f"{len(outputs)} tradução(ões) gravada(s), {len(removed)} removida(s)")
        return 0

    def save(self, pending, outputs, orphans, removed, prune):
        for output, text in outputs.items():
            (self.root / output).write_bytes(text.encode("utf-8"))
        for output in removed:
            (self.root / output).unlink(missing_ok=True)
        for source in orphans:
            del self.manifest[source]
        for source in pending:
            self.manifest[source] = self.entry(source)
        if prune:
            self.prune_cache()
        if self.manifest:
            write_json(self.root / MANIFEST_PATH, self.manifest)
            write_json(self.root / CACHE_PATH, self.cache)

    def prune_cache(self):
        """Remove do cache os trechos que nenhum original usa mais."""
        used = set()
        for source in self.sources:
            payloads = self.protect(parse(self.read(source)))
            used.update(payload.key for options in payloads.values() for payload in options)
        self.cache = {key: value for key, value in self.cache.items() if key in used}


def report(pipeline):
    """Lista os comentários mantidos em inglês, para revisão das regras."""
    for source in pipeline.sources:
        for line in parse(pipeline.read(source)).protected_comments:
            print(f"{source}: {line.strip()}")


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--file", help="traduz somente este arquivo original")
    parser.add_argument("--dry-run", action="store_true",
                        help="mostra o que seria enviado, sem traduzir")
    parser.add_argument("--report", action="store_true",
                        help="lista os comentários de blocos mantidos em inglês")
    args = parser.parse_args(argv)
    root = Path(__file__).resolve().parent.parent
    try:
        folders_translate = read_folders(os.environ.get("FOLDERS_TRANSLATE"))
        pipeline = Pipeline(root, folders_translate, repository=github_repository(root))
        if args.report:
            report(pipeline)
            return 0
        return pipeline.run(only=args.file or None, dry_run=args.dry_run)
    except TranslationError as error:
        print(f"ERRO: {error}", file=sys.stderr)
        return EXIT_ERROR


if __name__ == "__main__":
    sys.exit(main())
