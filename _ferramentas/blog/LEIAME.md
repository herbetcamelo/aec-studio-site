# Ferramentas do blog AEC Studio (trilhas de incorporação)

Esta branch (`blog-ferramentas`) não vai para produção. Ela guarda o gerador de páginas e o padrão editorial usados nos artigos das trilhas.

## Como gerar um artigo

1. Escreva o corpo do artigo como um fragmento HTML, no mesmo formato de `exemplos/o-que-e-imovel.html`. Use as classes `kicker`, `meta`, `answer`, `box30`, `legal`, `note`, `tbl`, `check`, `sources`, `hist` e `disc`. Ponha `{{QUIZ}}` antes do parágrafo do botão de WhatsApp e `{{AUTHOR}}` antes das fontes.
2. Escreva o quiz em JSON, no formato de `exemplos/o-que-e-imovel.json`: 10 perguntas com `q`, `o` (4 opções), `a` (índice da certa) e `e` (explicação citando o artigo da lei). A ordem das opções é embaralhada na página.
3. Crie um `posts.json` como `exemplos/posts.json`, com `slug`, `src`, `quiz`, `date` (AAAA-MM-DD), `title` e `desc`.
4. Na raiz do repositório, rode `python3 _ferramentas/blog/build.py caminho/do/posts.json`. O gerador usa como modelo `blog/entidades-mercado-imobiliario-ceara/index.html` e cria `blog/<slug>/index.html`.
5. Adicione os cards no topo de `blog/index.html`, dentro de `<div class="posts">`, no formato dos cards existentes.
6. Não versione os rascunhos nem o `posts.json` na branch do artigo; versione só `blog/<slug>/` e `blog/index.html`.

## Padrão editorial (aprovado pelo Herbet)

- Comece com a resposta direta (`answer`), depois "Em 30 segundos" e o quadro "Base legal".
- Cada afirmação jurídica vem com o artigo da lei, conferido no texto oficial (Planalto, Câmara, Senado, prefeitura). Não invente nada. Se não confirmar, não escreva.
- Doutrina: só cite obras e autores reais e conferidos (Caio Mário, Melhim Chalhub, Marcos da Costa Salomão e Christiano Cassettari, João da Rocha Lima Jr.). Não ponha frases na boca deles; indique as obras em "Para aprofundar".
- Exemplo em Fortaleza em todo artigo. Se não houver número verificável, marque o exemplo como hipotético.
- Caixa "Como aplicar" com ações práticas.
- Meta: "Por Herbet Batista, engenheiro civil", "Publicado em", "Atualizado em … · Revisado por Herbet Batista", tempo de leitura.
- Fim: quiz de 10 perguntas, botão de WhatsApp com `data-lead` próprio, autor, fontes com links, histórico de revisões e aviso: "Informações conferidas em fontes oficiais até <data>. Este artigo é informativo e não substitui a orientação de advogado ou do cartório de registro de imóveis para um caso concreto."
- **Artigo denso x curto:** o assunto explicativo fica no artigo denso. O curto não repete a explicação: resume em uma ou duas frases e aponta para o denso com link. Quando um tema já foi explicado num artigo publicado, o novo artigo aprofunda o que faltou e aponta para o anterior, sem repetir.
- **Tipo de cada afirmação (decisão do Herbet, 20/12/2026).** O texto deixa claro de qual tipo é cada afirmação:
  1. **Lei ou norma:** cite o artigo, conferido no texto oficial.
  2. **Jurisprudência:** cite tribunal, número e data (ex.: STJ, Súmula 375).
  3. **Doutrina:** só obra real e conferida.
  4. **Prática de mercado ou de cartório:** escreva "Na prática, é comum que…" e, logo depois, "Após busca em <fontes> até <data>, não encontramos norma que estabeleça essa exigência." Nunca apresente prática como regra legal (ex.: prazo de validade de certidão que nenhuma norma fixa).
  5. **Opinião ou percepção:** não entra no corpo do artigo. Se o Herbet quiser registrá-la, vai num box separado, identificado como opinião do autor.
  Na dúvida entre 1 e 4, trate como 4. Explique riscos pelo fundamento legal (ex.: fraude contra credores, fraude à execução, CTN art. 185), não por presunção sobre as intenções das pessoas, e não faça afirmações gerais sobre a conduta de órgãos públicos sem prova.
- **Estado da Arte da trilha:** ao fim de cada trilha, uma revisão confere se leis, jurisprudência e doutrina citadas mudaram e se os artigos continuam coesos, coerentes e atualizados, antes de fechar a trilha.
- Linguagem simples, frases curtas, português do Brasil.
- Confira na tela do celular (390 px): sem rolagem lateral, quiz funcionando do início ao fim.
