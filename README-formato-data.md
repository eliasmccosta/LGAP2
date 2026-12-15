# Formato de data brasileiro — LGAP

Mudanças em `config/_default/params.yaml`:
- `locale.date_format`: `Jan 2, 2006` → `2 de Jan de 2006` (ex.: 15 de dez. de 2026)
- `locale.time_format`: `3:04 PM` → `15:04` (24h)
- `publications.date_format`: `January 2006` → `January de 2006` (ex.: dezembro de 2026)

Os meses já saem em português porque `config/_default/languages.yaml` usa `locale: pt-br`.

## Como publicar
Descompacte este zip **na raiz da pasta LGAP2**, mesclando as pastas (sem criar subpasta `formato-data`), depois:

```bash
git add -A
git commit -m "Formato de data brasileiro"
git push
```

Se os arquivos caírem numa subpasta `formato-data/`, corrija com:
```bash
cp -r formato-data/. .
rm -rf formato-data
git add -A
git commit -m "Move formato de data para a raiz"
git push
```
