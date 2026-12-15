# LGAP2 — site do LGAP atualizado para o Hugo novo

Cópia atualizada do site https://lgapifto.netlify.app/ (Laboratório de
GeoTecnologias e Agricultura Preditiva), feita a partir do repositório
https://github.com/eliasmccosta/LGAP1. A pasta LGAP1 original não foi alterada.

## O que mudou

- Hugo: de 0.135.0 (versão fixada no Netlify) para **0.172.3**, testado e
  gerando o site sem erros (146 páginas).
- Módulos Hugo Blox atualizados: blox-core 0.4.1, blox-seo 0.3.1,
  blox-plugin-decap-cms 0.2.0, blox-plugin-netlify 1.2.0.
- O tema blox-bootstrap/v5 foi descontinuado pelo Hugo Blox e usa APIs que o
  Hugo novo removeu (`.Site.Data`, `.Site.AllPages`). Para manter o mesmo
  visual e conteúdo, os templates do tema foram copiados para a pasta
  `layouts/` do projeto e corrigidos (`site.Data` → `hugo.Data`,
  `site.LanguageCode` → `site.Language.Locale`, `.IsNode` → `.IsBranch`).
  Ou seja: o visual continua o mesmo, mas agora os templates moram no projeto.
- Configuração: `imaging.quality` virou `imaging.jpeg.quality` /
  `imaging.webp.quality`; `languageCode` virou `locale` em languages.yaml;
  `baseURL` corrigida para https://lgapifto.netlify.app/ (estava a da página
  pessoal).
- Equipe: adicionado Luís Otávio de Paula Cruz em
  `content/authors/Luis/_index.md` (7º período, bolsista PIBIC, grupo
  Graduandos). **Falta a foto**: coloque um `avatar.jpeg` nessa pasta.
- `netlify.toml`: HUGO_VERSION 0.172.3 e o comando de build baixa o Dart Sass
  (o Hugo novo não compila SCSS sem ele).
- `.Rprofile` novo, fixando a versão do Hugo no blogdown.

## Avisos que restam (não impedem a geração)

- Avisos de depreciação do Dart Sass sobre o Bootstrap antigo (centenas,
  inofensivos) e de `.Params.summary/date/lastmod` em alguns templates.
  Numa versão futura do Hugo esses podem virar erro; por isso a versão está
  fixada em 0.172.3.
- A página inicial ainda menciona o Campus Pedro Afonso em alguns textos, e
  alunos antigos continuam na equipe — isso é conteúdo, para você revisar.

## Testar no seu computador

Pré-requisitos: R + blogdown, Hugo 0.172.3, Go e **Dart Sass** no PATH
(sem o Dart Sass o erro é "Dart Sass not found").

```bash
# Go (se ainda não instalou)
sudo apt install golang-go
# Dart Sass
sudo npm install -g sass   # ou baixe de https://github.com/sass/dart-sass/releases
sass --version
```

No RStudio, abrindo o projeto LGAP2 (arquivo LGAP2.Rproj):

```r
blogdown::install_hugo(version = "0.172.3")
options(blogdown.server.timeout = 600)
blogdown::serve_site()
```

Confira a página Equipe: o Luís deve aparecer em Graduandos (sem foto até
você adicionar o avatar.jpeg).

## Publicar (quando aprovar)

Não foi feito push nenhum. Para publicar, o caminho seguro é criar um
repositório novo no GitHub (ex.: LGAP2), conectar um site novo no Netlify
para testar, e só depois apontar o lgapifto para ele:

```bash
cd LGAP2
git init
git add .
git commit -m "LGAP2: atualiza Hugo para 0.172.3 e adiciona Luis a equipe"
git branch -M main
git remote add origin https://github.com/eliasmccosta/LGAP2.git
git push -u origin main
```

No Netlify, o `netlify.toml` já traz versão do Hugo e comando de build
prontos. Alternativa: substituir o conteúdo do repositório LGAP1 pelo da
LGAP2 — mas aí o site atual muda na hora do push, sem teste prévio.
