# Correção de SEO e compartilhamento do LGAP

Descompacte na raiz da LGAP2, mesclando as pastas, sem subpasta.

O que muda em `config/_default/params.yaml`:
- Descrição do site em português, no lugar do texto em inglês do tema. É essa descrição que aparece no Google e ao compartilhar o link no WhatsApp e nas redes.
- Nome da organização preenchido.
- Twitter do tema (`GetResearchDev`) removido.
- Repositório corrigido de LGAP1/main para LGAP2/master.

A imagem de compartilhamento já é a logo nova (og:image), não precisou mexer.

Publicar:
```bash
git add -A
git commit -m "Corrige descrição de SEO e compartilhamento do site"
git push
```
