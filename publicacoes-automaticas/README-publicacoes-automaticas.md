# Publicações automáticas do LGAP (via ORCID)

Automação que mantém a página de Publicações do site atualizada a partir
do ORCID do Elias (**0000-0003-3630-1174**), trazendo **somente artigos**
(journal-article). O Lattes não pode ser lido automaticamente (captcha),
por isso a fonte é o ORCID.

## Como ativar (uma vez só)

1. Descompacte `publicacoes-automaticas.zip` **na raiz da pasta LGAP2**,
   mesclando com as pastas que já existem. Não deixe uma subpasta
   `publicacoes-automaticas` no meio: os arquivos precisam ficar em
   `scripts/`, `.github/workflows/` e `content/publication/` da LGAP2.
   Se isso acontecer, corrija com:
   `cp -r publicacoes-automaticas/. . && rm -rf publicacoes-automaticas`
2. No terminal, dentro da LGAP2:
   ```bash
   git add -A
   git commit -m "Publicações automáticas a partir do ORCID"
   git push
   ```
3. Se o GitHub pedir, habilite a aba **Actions**. Para testar na hora:
   Actions → **Atualizar publicações** → **Run workflow**.

O pacote já traz 14 artigos gerados que faltavam no site, então a página
de Publicações já nasce atualizada na primeira publicação. O Netlify
republica sozinho a cada commit.

## Como funciona depois

- Toda **segunda-feira às 9h** (horário de Araguatins) a rotina lê o
  ORCID, cria página para artigo novo em `content/publication/`
  (com `index.md` + `cite.bib`, metadados enriquecidos pelo Crossref:
  autores, revista, data, resumo e DOI), faz commit e o Netlify
  republica.
- Só entram **artigos** (journal-article). Livros, capítulos, trabalhos
  em evento e outros tipos ficam de fora.
- Artigo que já está no site (mesmo DOI ou mesmo título) é ignorado:
  nada é duplicado, sobrescrito ou apagado. Publicação manual sua
  também nunca é mexida.

## IMPORTANTE: manter o ORCID atualizado

A automação só enxerga o que estiver no ORCID. Como você atualiza o
Lattes com mais frequência, faça a ponte entre os dois:

- O Lattes tem integração com o ORCID: no seu Currículo Lattes, na área
  de dados gerais/identificadores, vincule seu ORCID
  (0000-0003-3630-1174). Com o vínculo, produções podem ser exportadas
  do Lattes para o ORCID.
- Ao cadastrar um artigo novo no Lattes, cadastre também no ORCID
  (orcid.org → Works → Add works → Add DOI, colando o DOI do artigo é
  o jeito mais rápido, ele preenche tudo sozinho), ou exporte pelo
  Lattes. Sem isso, o artigo não aparece no site.
- Dica: muitas revistas já depositam o artigo no ORCID automaticamente
  quando você informa seu ORCID na submissão. Informe sempre.

## Ajustes

- Trocar o pesquisador: mude a linha `ORCID_ID = "..."` no começo de
  `scripts/atualizar_publicacoes.py`.
- Mudar o dia/hora: edite o `cron` em
  `.github/workflows/atualizar-publicacoes.yml`
  (`"0 12 * * 1"` = segunda, 12:00 UTC = 09:00 em Araguatins).
- Artigo gerado sem foto de capa: se quiser, coloque um `featured.jpg`
  na pasta do artigo em `content/publication/<pasta>/`.
