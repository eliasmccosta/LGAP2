# Projetos e Cursos no site do LGAP

Este pacote adiciona duas seções novas ao site: **Projetos** e **Cursos**, já com conteúdo inicial.

## O que tem no pacote

- `content/project/_index.md` — página da lista de projetos
- `content/project/pibic-aptidao-agricola-araguatins/index.md` — projeto PIBIC do Luís Otávio, em andamento
- `content/curso/_index.md` — página da lista de cursos
- `content/curso/interpretacao-analise-solo/index.md`
- `content/curso/mapeamento-digital-solos-qgis/index.md`
- `content/curso/estatistica-r-ciencias-agrarias/index.md`
- `content/curso/geotecnologias-sensoriamento-remoto/index.md`
- `config/_default/menus.yaml` — menu atualizado, com Projetos e Cursos. **Atenção: este arquivo substitui o menu atual.** A ordem ficou: Tour, Notícias, Equipe, Projetos, Cursos, Eventos, Publicações, Contato.

Os cursos estão como oferta do laboratório, sem datas nem valores definidos. A carga horária está marcada como sugerida/a definir. Edite cada curso quando tiver turma, data e valor.

## Como publicar

1. Descompacte o zip **na raiz da pasta LGAP2**, mesclando com as pastas que já existem. Não deixe os arquivos dentro de uma subpasta `projetos-e-cursos`.
2. No terminal, dentro da pasta LGAP2:

```bash
git add -A
git commit -m "Adiciona seções de Projetos e Cursos"
git push
```

3. O Netlify republica sozinho em poucos minutos. Confira em:
   - https://lgapifto.netlify.app/project/
   - https://lgapifto.netlify.app/curso/

## Como adicionar um projeto ou curso novo

1. Copie uma pasta existente dentro de `content/project/` ou `content/curso/` e renomeie com um nome curto, sem acentos nem espaços, por exemplo `content/project/novo-projeto/`.
2. Abra o `index.md` da pasta nova e troque título, data, autores, tags, resumo e texto.
3. Se quiser foto de capa, coloque uma imagem chamada `featured.jpg` dentro da mesma pasta.
4. Faça commit e push como acima.

Para apagar um projeto ou curso, apague a pasta dele e faça commit e push.
