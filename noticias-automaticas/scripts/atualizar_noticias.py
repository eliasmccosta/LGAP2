#!/usr/bin/env python3
"""Atualiza as notícias do LGAP a partir do RSS do IFTO Campus Araguatins.

Lê o feed RSS oficial do campus e, para cada notícia ainda não publicada,
cria content/post/<slug>/index.md com título, data, resumo e link para a
notícia completa no site do IFTO. Nunca sobrescreve posts existentes.
Depois de adicionar as novas, apaga as notícias automáticas mais antigas,
mantendo só as MAX_NOTICIAS mais recentes. Notícias manuais do laboratório
(sem a marca params.source: ifto-araguatins) nunca são apagadas.
Rodar várias vezes é seguro (idempotente).

Uso: python3 scripts/atualizar_noticias.py
Só usa a biblioteca padrão do Python 3.
"""

import html
import shutil
import re
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from pathlib import Path

RSS_URL = "https://www.ifto.edu.br/araguatins/noticias-araguatins/RSS"
MAX_NOTICIAS = 12  # quantas notícias automáticas manter no site (as mais recentes)
LIMITE_FEED = 20  # no máximo as 20 notícias mais recentes do feed
RAIZ = Path(__file__).resolve().parent.parent
PASTA_POSTS = RAIZ / "content" / "post"


def texto(item, tag):
    el = item.find(tag)
    if el is None or el.text is None:
        return ""
    # Remove tags HTML que às vezes vêm na descrição e normaliza espaços.
    limpo = re.sub(r"<[^>]+>", " ", el.text)
    return re.sub(r"\s+", " ", html.unescape(limpo)).strip()


def slug_do_link(link, titulo):
    ultimo = link.rstrip("/").rsplit("/", 1)[-1]
    ultimo = re.sub(r"\.(view|html?)$", "", ultimo)
    base = ultimo or titulo
    base = unicodedata.normalize("NFKD", base).encode("ascii", "ignore").decode()
    slug = re.sub(r"[^a-zA-Z0-9]+", "-", base).strip("-").lower()
    return slug[:100].strip("-") or "noticia-ifto"


def data_do_item(pub_date):
    if pub_date:
        try:
            return datetime.fromisoformat(pub_date.replace("Z", "+00:00")).date()
        except ValueError:
            pass
        try:
            return parsedate_to_datetime(pub_date).date()
        except (TypeError, ValueError):
            pass
    return datetime.now(timezone.utc).date()


def yaml_str(valor):
    return '"' + valor.replace("\\", "\\\\").replace('"', '\\"') + '"'


def ler_data_e_origem(arquivo):
    """Retorna (data, eh_automatica) a partir do front matter do index.md."""
    try:
        texto_arquivo = arquivo.read_text(encoding="utf-8", errors="ignore")
    except OSError:
        return None, False
    if not texto_arquivo.startswith("---"):
        return None, False
    fim = texto_arquivo.find("\n---", 3)
    front = texto_arquivo[: fim if fim != -1 else 2000]
    automatica = bool(re.search(r"^\s*source:\s*ifto-araguatins\s*$", front, re.M))
    m = re.search(r"^date:\s*['\"]?(\d{4}-\d{2}-\d{2})", front, re.M)
    data = None
    if m:
        try:
            data = datetime.fromisoformat(m.group(1)).date()
        except ValueError:
            data = None
    return data, automatica


def apagar_antigas():
    """Mantém só as MAX_NOTICIAS notícias automáticas mais recentes.

    Só apaga pastas com params.source: ifto-araguatins. Notícias manuais
    do laboratório nunca são tocadas.
    """
    automaticas = []
    for pasta in PASTA_POSTS.iterdir():
        arquivo = pasta / "index.md"
        if not pasta.is_dir() or not arquivo.exists():
            continue
        data, automatica = ler_data_e_origem(arquivo)
        if automatica:
            automaticas.append((data, pasta))
    # Mais recentes primeiro; sem data vai para o fim (apagada antes).
    automaticas.sort(key=lambda x: (x[0] is not None, x[0]), reverse=True)
    apagadas = []
    for data, pasta in automaticas[MAX_NOTICIAS:]:
        shutil.rmtree(pasta)
        apagadas.append(f"{data.isoformat() if data else 'sem data'} - {pasta.name}")
    return apagadas


def main():
    req = urllib.request.Request(
        RSS_URL, headers={"User-Agent": "LGAP-IFTO-noticias/1.0"}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        feed = resp.read()

    itens = ET.fromstring(feed).findall(".//item")[:LIMITE_FEED]
    if not itens:
        print("Nenhuma notícia encontrada no RSS.")
        PASTA_POSTS.mkdir(parents=True, exist_ok=True)
        apagadas = apagar_antigas()
        if apagadas:
            print(f"{len(apagadas)} notícia(s) automática(s) antiga(s) apagada(s).")
        return 0

    PASTA_POSTS.mkdir(parents=True, exist_ok=True)
    criadas = []
    for item in itens:
        titulo = texto(item, "title")
        link = texto(item, "link")
        if not titulo or not link:
            continue
        descricao = texto(item, "description") or titulo
        data = data_do_item(texto(item, "pubDate"))
        slug = slug_do_link(link, titulo)
        pasta = PASTA_POSTS / slug
        arquivo = pasta / "index.md"
        if arquivo.exists():
            continue  # já publicada: nunca sobrescrever

        conteudo = f"""---
title: {yaml_str(titulo)}
date: {data.isoformat()}
summary: {yaml_str(descricao)}
external_link: {yaml_str(link)}
params:
  source: ifto-araguatins
---

{descricao}

<!--more-->

[Leia a notícia completa no site do IFTO Campus Araguatins]({link})
"""
        pasta.mkdir(parents=True, exist_ok=True)
        arquivo.write_text(conteudo, encoding="utf-8")
        criadas.append(f"{data.isoformat()} - {titulo} ({slug})")

    if criadas:
        print(f"{len(criadas)} notícia(s) nova(s) criada(s):")
        for linha in criadas:
            print(" -", linha)
    else:
        print("Nenhuma notícia nova. Tudo já estava publicado.")

    apagadas = apagar_antigas()
    if apagadas:
        print(f"{len(apagadas)} notícia(s) automática(s) antiga(s) apagada(s) "
              f"(mantidas as {MAX_NOTICIAS} mais recentes):")
        for linha in apagadas:
            print(" -", linha)
    return 0


if __name__ == "__main__":
    sys.exit(main())
