#!/usr/bin/env python3
"""Atualiza publicações do LGAP a partir do ORCID (somente artigos).

Lê os trabalhos do ORCID, filtra apenas journal-article, enriquece os
metadados pelo Crossref (quando há DOI) e cria uma pasta por artigo novo
em content/publication/<slug>/ com index.md + cite.bib.

Nunca sobrescreve nem apaga publicação existente. Artigos já presentes
(mesmo DOI ou mesmo título) são ignorados, então rodar de novo não
duplica nada.

Para trocar o pesquisador, mude ORCID_ID abaixo.
"""
import json
import re
import sys
import unicodedata
import urllib.parse
import urllib.request
from pathlib import Path

ORCID_ID = "0000-0003-3630-1174"  # Elias Mendes Costa
RAIZ = Path(__file__).resolve().parent.parent
PASTA_PUBLICACOES = RAIZ / "content" / "publication"
USER_AGENT = "LGAP-publicacoes/1.0 (mailto:elias.costa@ifto.edu.br)"


def buscar_json(url):
    req = urllib.request.Request(
        url, headers={"Accept": "application/json", "User-Agent": USER_AGENT}
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        return json.loads(resp.read().decode("utf-8"))


def normalizar(texto):
    texto = unicodedata.normalize("NFKD", texto or "")
    texto = "".join(c for c in texto if not unicodedata.combining(c))
    return re.sub(r"[^a-z0-9]+", " ", texto.lower()).strip()


def slugificar(titulo, ano):
    base = normalizar(titulo).replace(" ", "-")
    palavras = base.split("-")[:8]
    slug = "-".join(p for p in palavras if p)[:70].strip("-")
    return f"{slug}-{ano}" if ano else slug


def yaml_str(texto):
    return "'" + (texto or "").replace("'", "''").replace("\n", " ").strip() + "'"


def existentes():
    """DOIs e títulos já publicados no site, para não duplicar."""
    dois, titulos = set(), set()
    if not PASTA_PUBLICACOES.exists():
        return dois, titulos
    for arquivo in PASTA_PUBLICACOES.rglob("*"):
        if arquivo.name not in ("index.md", "cite.bib") or not arquivo.is_file():
            continue
        texto = arquivo.read_text(encoding="utf-8", errors="ignore")
        for doi in re.findall(r"10\.\d{4,9}/[^\s'\"},]+", texto):
            dois.add(doi.rstrip(".").lower())
        m = re.search(r"^title:\s*['\"]?(.+?)['\"]?\s*$", texto, re.M)
        if m:
            titulos.add(normalizar(m.group(1)))
    return dois, titulos


def dados_crossref(doi):
    if not doi:
        return {}
    try:
        dados = buscar_json(
            "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        ).get("message", {})
    except Exception as exc:  # Crossref fora do ar: usa só o ORCID
        print(f"  aviso: Crossref falhou para {doi}: {exc}")
        return {}
    autores = []
    for a in dados.get("author", []):
        nome = " ".join(p for p in [a.get("given"), a.get("family")] if p)
        if nome:
            autores.append(nome)
    data = (
        dados.get("published-print")
        or dados.get("published-online")
        or dados.get("published")
        or {}
    )
    partes = (data.get("date-parts") or [[None]])[0]
    resumo = re.sub(r"<[^>]+>", " ", dados.get("abstract", ""))
    resumo = re.sub(r"\s+", " ", resumo).strip()
    return {
        "autores": autores,
        "revista": (dados.get("container-title") or [""])[0],
        "ano": partes[0] if partes else None,
        "mes": partes[1] if len(partes) > 1 else None,
        "dia": partes[2] if len(partes) > 2 else None,
        "resumo": resumo,
        "volume": dados.get("volume", ""),
        "paginas": dados.get("page", ""),
    }


def main():
    url = f"https://pub.orcid.org/v3.0/{ORCID_ID}/works"
    grupos = buscar_json(url).get("group", [])
    dois_existentes, titulos_existentes = existentes()
    criadas, ignoradas = [], []

    for grupo in grupos:
        resumo_orcid = grupo["work-summary"][0]
        if resumo_orcid.get("type") != "journal-article":
            continue
        titulo = resumo_orcid["title"]["title"]["value"].strip()
        doi = ""
        for ext in resumo_orcid.get("external-ids", {}).get("external-id", []):
            if ext.get("external-id-type") == "doi":
                doi = ext["external-id-value"].strip().lower()
                break
        if (doi and doi in dois_existentes) or normalizar(titulo) in titulos_existentes:
            ignoradas.append(titulo)
            continue

        extra = dados_crossref(doi)
        data_orcid = resumo_orcid.get("publication-date") or {}

        def parte(nome, padrao=None):
            valor = (data_orcid.get(nome) or {}).get("value")
            return int(valor) if valor else padrao

        ano = extra.get("ano") or parte("year")
        mes = extra.get("mes") or parte("month", 1) or 1
        dia = extra.get("dia") or parte("day", 1) or 1
        revista = extra.get("revista") or (
            (resumo_orcid.get("journal-title") or {}).get("value", "")
        )
        autores = extra.get("autores") or ["Elias Mendes Costa"]
        # No site, o perfil do Elias é a pasta "Elias": usa esse nome
        # para o tema ligar o artigo à página dele na equipe.
        autores = ["Elias" if normalizar(a) == "elias mendes costa" else a
                   for a in autores]
        data = f"{ano:04d}-{mes:02d}-{dia:02d}" if ano else "2000-01-01"
        slug = slugificar(titulo, ano)
        pasta = PASTA_PUBLICACOES / slug
        if pasta.exists():
            ignoradas.append(titulo)
            continue

        publicacao = f"In *{revista}*" if revista else ""
        if extra.get("volume"):
            publicacao = f"In *{revista}, {extra['volume']}*"
        linhas_autores = "\n".join(f"- {yaml_str(a)}" for a in autores)
        index = f"""---
title: {yaml_str(titulo)}

authors:
{linhas_autores}

date: '{data}T00:00:00Z'
doi: {yaml_str(doi)}

publishDate: '{data}T00:00:00Z'

publication_types: ['2']

publication: {yaml_str(publicacao)}
publication_short: {yaml_str(f'In *{revista}*' if revista else '')}

abstract: {yaml_str(extra.get('resumo', ''))}

summary: ''

tags: []

featured: false

url_pdf: ''
url_code: ''
url_dataset: ''
url_poster: ''
url_project: ''
url_slides: ''
url_source: {yaml_str(f'https://doi.org/{doi}' if doi else '')}
url_video: ''

params:
  source: orcid
---

"""
        chave = slug.replace("-", "")[:40]
        autores_bib = " and ".join(
            a if a != "Elias" else "Costa, Elias Mendes" for a in autores
        )
        bib = f"""@article{{{chave},
  author = {{{autores_bib}}},
  title = {{{titulo}}},
  journal = {{{revista}}},
  year = {{{ano or ''}}},
  volume = {{{extra.get('volume', '')}}},
  pages = {{{extra.get('paginas', '')}}},
  doi = {{{doi}}},
  url = {{https://doi.org/{doi}}}
}}
"""
        pasta.mkdir(parents=True)
        (pasta / "index.md").write_text(index, encoding="utf-8")
        (pasta / "cite.bib").write_text(bib, encoding="utf-8")
        criadas.append(f"{ano} - {titulo}")
        if doi:
            dois_existentes.add(doi)
        titulos_existentes.add(normalizar(titulo))

    print(f"Artigos no ORCID verificados; {len(criadas)} publicação(ões) nova(s):")
    for item in criadas:
        print(f"  + {item}")
    print(f"{len(ignoradas)} artigo(s) já estavam no site e foram ignorados.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
