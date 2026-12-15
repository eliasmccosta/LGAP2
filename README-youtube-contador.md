# YouTube + contador de visitas no rodapé do LGAP

Adiciona ao rodapé de todas as páginas do site:

- Link para o YouTube do laboratório: https://www.youtube.com/@pedometriafacil5290
  (ícone do YouTube + texto "YouTube", abre em nova aba).
- Contador de visitas simples e gratuito, em selo discreto "visitas | N",
  pelo serviço visitor-badge.laobi.icu, sem cadastro nem conta.
  Identificador usado: `lgapifto.netlify.app`.

## Sobre o contador

- Ele conta cada carregamento de página em que o rodapé aparece
  (não é número de visitantes únicos).
- A contagem começa agora, do zero (mais os testes feitos na criação).
- É um selo de terceiro: a imagem é carregada do serviço
  visitor-badge.laobi.icu a cada visita. Se o serviço sair do ar,
  o selo some, mas o site continua funcionando normalmente.
- Para zerar ou trocar, basta mudar o `page_id` no arquivo
  `layouts/partials/components/footers/minimal.html`.

## Como publicar

1. Descompacte o `youtube-contador.zip` **na raiz da pasta LGAP2**,
   mesclando as pastas. Não deixe criar a subpasta `youtube-contador`
   dentro da LGAP2 — se criar, mova o conteúdo para a raiz antes.
2. Rode:

```bash
git add -A
git commit -m "Adiciona YouTube e contador de visitas no rodapé"
git push
```

O Netlify republica sozinho em poucos minutos.

## Arquivo alterado

- `layouts/partials/components/footers/minimal.html`
  (só acrescenta o bloco do YouTube + contador antes da licença;
  nenhum outro arquivo muda)

Testado com Hugo 0.172.3 + Dart Sass: build sem erros, rodapé da
página inicial com o link do YouTube e a imagem do contador.
