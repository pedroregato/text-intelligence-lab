# TIL Glossary

O glossário evoluiu para uma arquitetura bilíngue e estruturada.

## Versões para leitura

- [Glossário PT-BR](glossary.pt-BR.md)
- [Glossary EN](glossary.en.md)

## Fonte e interface

- [Base estruturada](glossary.yaml)
- [Extensões curriculares](glossary.extensions.yaml)
- [Interface HTML interativa](web/index.html): busca ao digitar (ignora acentos e maiúsculas), destaque dos trechos encontrados, filtros por categoria, aula, origem (ex.: Decision Lab 01) e letra, link para a aula no GitHub e no Kaggle, e URL compartilhável (`?q=drift&aula=13`). Atalho `/` foca a busca.
- [Modelo da interface](web_template.html)
- [Gerador](build_glossary.py)

> `glossary.yaml` fornece a base estruturada e `glossary.extensions.yaml` recebe pequenas adições curriculares. O gerador mescla as duas fontes e rejeita IDs duplicados. As versões Markdown (em ordem alfabética, com índice) e HTML são apresentações derivadas. Termos que aparecem em exercícios fora das aulas, como o Decision Lab 01, usam o campo opcional `appears_in`.
