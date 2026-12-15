# Tradução da interface do site do LGAP para português

Este pacote traduz os textos restantes da interface do site que ainda estavam em inglês.

## O que foi traduzido

- Formulário de contato: Nome, E-mail, Mensagem, Enviar
- Link "Book an appointment" → "Conheça o Campus Araguatins"
- Título da página da equipe: "People" → "Equipe"
- "Last updated on" → "Atualizado em"
- Busca: "Buscar", "Buscar...", "Nenhum resultado encontrado"
- Botões de publicações: Citar, Copiar, Baixar, PDF, Slides, Vídeo, Código, Dados etc.
- Resumo, Autores, Formação, Interesses, Publicações, Projetos, Notícias, Evento, Local, Data
- Tema claro/escuro/automático, Fechar, Anterior/Próximo do carrossel
- Telefone formatado: 55 (63) 99101-3146

## Como funciona

O arquivo principal é `i18n/en.yaml`, com os textos da interface em português.
O código de idioma continua `en` de propósito, para **não mudar nenhuma URL**
do site (nada de `/pt/` na frente dos endereços). Só os textos exibidos mudam.

## Como publicar

1. Descompacte o zip **na raiz da pasta LGAP2**, mesclando com as pastas
   existentes. Não deixe uma subpasta `traducao-site` dentro do projeto.
   Se isso acontecer, corrija com:
   ```bash
   cp -r traducao-site/. .
   rm -rf traducao-site
   ```
2. No terminal, dentro da pasta LGAP2:
   ```bash
   git add -A
   git commit -m "Traduz interface do site para português"
   git push
   ```
3. O Netlify republica sozinho em poucos minutos. Confira em
   https://lgapifto.netlify.app/contact/ e https://lgapifto.netlify.app/people/

## Observação

Títulos de artigos e notícias em inglês continuam como foram publicados,
pois são o título original do trabalho. Isso é o esperado.
