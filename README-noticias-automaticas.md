# Notícias automáticas do IFTO Campus Araguatins no LGAP

Automação que busca as notícias do Campus Araguatins no RSS oficial
(https://www.ifto.edu.br/araguatins/noticias-araguatins/RSS) e publica no
site do LGAP, sem você precisar fazer nada no dia a dia.

Só são copiados **título, data, resumo e link** para a notícia completa no
site do IFTO. O texto inteiro não é copiado.

## O que tem no zip

- `scripts/atualizar_noticias.py` — script que lê o RSS, cria as notícias
  novas em `content/post/` e apaga as notícias automáticas mais antigas,
  mantendo só as 12 mais recentes. Nunca sobrescreve posts existentes e
  nunca apaga notícias manuais do laboratório.
- `.github/workflows/atualizar-noticias.yml` — rotina do GitHub Actions que
  roda o script todo dia às 09:00 (horário de Araguatins) e publica as
  notícias novas com commit automático.
- `content/post/` — as 12 notícias atuais do campus, já geradas, para o site
  já nascer atualizado na primeira publicação. Se preferir começar vazio, é
  só não copiar essa pasta: a rotina cria as notícias na primeira rodada.

## Como instalar

1. Descompacte `noticias-automaticas.zip` **dentro da raiz da pasta LGAP2**
   (a pasta que tem o `LGAP2.Rproj`), de forma que fiquem:
   `LGAP2/scripts/`, `LGAP2/.github/` e `LGAP2/content/post/` com as notícias.
2. No terminal, dentro da pasta LGAP2:

```bash
git add .
git commit -m "Notícias automáticas do IFTO Campus Araguatins"
git push
```

3. Se o GitHub pedir para habilitar as Actions no repositório, aceite:
   aba **Actions** do repositório LGAP2 → botão para habilitar os workflows.
4. Para testar na hora, sem esperar o dia seguinte:
   aba **Actions** → **Atualizar notícias** → **Run workflow** → **Run workflow**.
5. O Netlify percebe cada commit novo e republica o site automaticamente,
   tanto o seu push quanto os commits automáticos da rotina.

## Como funciona depois

- Todo dia às 09:00 a rotina lê o RSS do campus. Se houver notícia nova,
  ela cria a pastinha em `content/post/`, faz commit e push sozinha, e o
  Netlify republica. Se não houver nada novo, nada acontece.
- **Notícias velhas são apagadas automaticamente:** o site mantém só as
  **12 notícias automáticas mais recentes** do campus. Quando uma notícia
  nova entra e passa de 12, a automática mais antiga é apagada na mesma
  rodada. Notícias próprias do laboratório, criadas manualmente sem a marca
  `source: ifto-araguatins`, **nunca** são apagadas pela automação.
- Para mudar a quantidade mantida, edite a linha `MAX_NOTICIAS = 12` no
  começo de `scripts/atualizar_noticias.py` (por exemplo, `MAX_NOTICIAS = 20`
  para manter 20) e faça commit/push.
- Notícias próprias do laboratório continuam do mesmo jeito manual:
  criar uma pastinha em `content/post/` com `index.md` e foto `featured.jpg`.
- Para tirar uma notícia automática do site antes da hora, apague a
  pastinha dela em `content/post/` e faça commit/push. Atenção: se a
  notícia ainda estiver no RSS do campus (as 12 mais recentes), a rotina
  vai criá-la de novo no dia seguinte.

## Remover a notícia antiga do vestibular

A notícia de dezembro de 2024 fica em `content/post/vestibular2025/`.
Para remover:

```bash
git rm -r content/post/vestibular2025
git commit -m "Remove notícia antiga do vestibular"
git push
```

## Testar localmente (opcional)

```bash
python3 scripts/atualizar_noticias.py
blogdown::serve_site()   # no RStudio, para ver o resultado
```

Rodar o script várias vezes é seguro: ele só cria notícias que ainda não
existem e mantém no máximo as 12 automáticas mais recentes.
