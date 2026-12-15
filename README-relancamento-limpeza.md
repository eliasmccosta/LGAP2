# Relançamento + limpeza do site LGAP

Três coisas de uma vez:

1. **Notícia de relançamento** (`content/post/lgap-site-atualizado/index.md`, 15/12/2026):
   conta as novidades — equipe, projetos, cursos, notícias automáticas do campus,
   publicações automáticas pelo ORCID e interface/datas em português.
   É notícia manual (sem a marca das notícias automáticas), então a rotina diária
   nunca apaga ela. Se quiser foto de capa, coloque um `featured.jpg` na pasta
   `content/post/lgap-site-atualizado/` antes do commit.

2. **Apagar a notícia antiga do vestibular** (`content/post/vestibular2025/`,
   de dezembro de 2024, com a imagem `featured.jpg` junto). Zip não apaga arquivo,
   por isso a exclusão é pelo comando `git rm` abaixo.

3. **Duplicidade do artigo RapidEye 2016 resolvida**: fica a versão em português
   (`content/publication/processamento-de-imagens-rapideye-no-mapeamento-de-uso-2016/`),
   que tem o título como publicado e o DOI correto
   (10.1590/s0100-204x2016000900040, Pesquisa Agropecuária Brasileira 51(9): 1417-1427).
   Ela foi enriquecida com o link do PDF na SciELO, as tags e a imagem de capa da
   versão antiga. A versão em inglês (`content/publication/PAB2016/`) é apagada:
   tinha DOI errado (de outro artigo), citação de exemplo do tema e links de
   demonstração. A rotina semanal do ORCID não recria a duplicidade, porque
   reconhece o artigo pelo DOI que ficou.

## Como aplicar

Descompacte o zip **na raiz da pasta LGAP2**, mesclando as pastas
(sem deixar subpasta `relancamento-limpeza`). Depois rode, na raiz da LGAP2:

```bash
git rm -r content/post/vestibular2025
git rm -r content/publication/PAB2016
git add -A
git commit -m "Notícia de relançamento, apaga vestibular antigo e resolve duplicidade RapidEye"
git push
```

Em poucos minutos o Netlify republica: a notícia de relançamento aparece no topo
das Notícias, a do vestibular some e as Publicações ficam com um único RapidEye 2016.
