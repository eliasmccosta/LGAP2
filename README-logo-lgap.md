# Logo do LGAP no site

Nova logo (opção 1: planta, solo, globo e satélite) no cabeçalho e como favicon.

## Arquivos
- `assets/media/logo.png` — logo horizontal (emblema + LGAP), fundo transparente. O tema mostra automaticamente no cabeçalho no lugar do título em texto.
- `assets/media/icon.png` — só o emblema, quadrado 512x512, usado como favicon/ícone do site.
- `logo-lgap.png` (avulso, fora do zip) — versão completa vertical para uso em documentos, slides e redes sociais.

Nenhuma configuração foi alterada: o `show_logo` já estava ligado, só faltava o arquivo da logo.

## Como publicar
Descompacte o zip **na raiz da pasta LGAP2**, mesclando as pastas (sem deixar subpasta `logo-lgap`), e rode:

```bash
git add -A
git commit -m "Adiciona logo do LGAP no cabeçalho e favicon"
git push
```

O Netlify republica sozinho. Se a logo antiga/título ainda aparecer, recarregue a página (cache).
