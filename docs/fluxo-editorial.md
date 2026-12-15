# Fluxo editorial do Sussurros do Saber

Este documento apresenta a sequência operacional da Skill. As instruções completas, incluindo critérios por género e exemplos de execução, estão em [SKILL.md](../SKILL.md).

## Percurso de trabalho

1. **Definir o tema:** delimitar o fenómeno, o público, a relevância e a pergunta editorial.
2. **Planear a investigação:** registar objectivos, conceitos, afirmações a verificar, fontes previstas e limitações.
3. **Pesquisar:** consultar fontes primárias e secundárias adequadas à área; registar bases, expressões, datas e filtros realmente utilizados.
4. **Seleccionar fontes:** verificar autoria, publicação, metodologia, DOI/URL, correcções, retracções e adequação da fonte à afirmação.
5. **Construir a matriz de evidências:** relacionar afirmações, fontes, tipo de evidência, resultados, limitações e utilização no texto.
6. **Estruturar o artigo:** escolher uma arquitectura compatível com o género; não impor IMRaD a todos os textos.
7. **Redigir:** desenvolver uma explicação lógica, com terminologia correcta, citações próximas das afirmações e incertezas explícitas.
8. **Verificar referências:** conferir metadados, DOI/URL e correspondência entre citações no texto e lista final. APA 7 é a norma por defeito, salvo indicação diferente.
9. **Rever cientificamente:** testar conceitos, mecanismos, datas, unidades, causalidade, generalizações e conclusões.
10. **Rever metodologia:** quando aplicável, avaliar desenho, amostra, instrumentos, procedimentos, análise, risco de viés, ética e limitações.
11. **Rever a linguagem:** corrigir clareza, coerência, ortografia e terminologia, preservando a voz do autor.
12. **Preparar elementos visuais:** confirmar pertinência, origem, licença, atribuição, legenda e texto alternativo de cada imagem, tabela ou gráfico.
13. **Preparar metadados:** título, descrição, slug, resumo, palavras-chave, hierarquia de cabeçalhos e metadados sociais.
14. **Verificar ligações:** testar links internos e externos e seleccionar destinos contextualmente relevantes.
15. **Controlar e publicar:** confirmar referências, imagens, metadados, links, declarações e apresentação final; registar correcções posteriores.

## Modos de execução

- **Divulgação científica:** explicar conhecimento estabelecido e evidências emergentes a um público amplo.
- **Análise científica:** comparar estudos, interpretações, controvérsias e implicações.
- **Revisão de literatura:** definir pergunta, estratégia, critérios e síntese; só designar como sistemática quando o método o justificar.
- **Investigação original:** trabalhar apenas com dados, métodos e resultados efectivamente fornecidos e realizados.
- **Revisão de manuscrito:** diagnosticar problemas e propor correcções justificadas, preservando a intenção do autor.
- **Preparação para publicação:** adaptar o manuscrito às instruções oficiais e actuais da revista ou plataforma.

## Regras de integridade

- Não inventar autores, artigos, DOI, dados, resultados, métodos, aprovações éticas ou declarações.
- Não afirmar que uma base de dados foi consultada se isso não ocorreu.
- Não apresentar pesquisa limitada como exaustiva.
- Não converter correlação em causalidade.
- Não ocultar resultados contraditórios nem limitações relevantes.
- Não usar uma imagem sem verificar a origem e as condições de utilização.
- Para a imagem principal, consultar o [guia de capas editoriais](../.claude/skills/sussurros-scientific-editorial-workflow/references/capas-editoriais.md).
- Distinguir factos, resultados, hipóteses, interpretações e questões em aberto.
- Assinalar informação não confirmada em vez de a completar por adivinhação.

## Critérios de conclusão

Antes da entrega, confirmar que o texto responde à pergunta, corresponde ao género declarado, utiliza fontes verificáveis, sustenta as afirmações centrais, reconhece limitações, apresenta citações e referências consistentes e cumpre os requisitos visuais e técnicos aplicáveis.

A expressão «pronto para publicação» só deve ser utilizada depois de verificados os requisitos da publicação de destino. A responsabilidade científica e a decisão editorial permanecem com os autores e a equipa editorial.


## Módulos complementares

A sequência principal pode ser complementada por auditoria bibliográfica, avaliação da evidência, revisão sistemática ou de escopo, verificação ética, transparência sobre IA, reprodutibilidade, avaliação de revistas, revisão por pares e acompanhamento pós-publicação. A aplicação deve ser proporcional ao género e ao risco da tarefa. Consulte [funcionalidades avançadas](funcionalidades-avancadas.md) para os procedimentos.


## Modo de artigo científico aprofundado em Markdown

Para pedidos de artigos científicos completos, aplicar o modo específico documentado em [prompt-artigo-cientifico-markdown.md](prompt-artigo-cientifico-markdown.md). Inclui pesquisa aprofundada, citações e referências verificadas, selecção de gráficos baseada nos dados, imagens com licença e atribuição confirmadas, requisitos SEO e entrega em ficheiro Markdown.


## Modo de notícia e reportagem científica

Para notícias e reportagens, aplicar o modo específico descrito em [prompt-noticia-reportagem-cientifica.md](prompt-noticia-reportagem-cientifica.md). Confirmar datas e fontes primárias, distinguir informação jornalística de evidência científica, atribuir declarações, evitar cenas ou entrevistas inventadas e entregar em Markdown com metadados, fontes e imagens devidamente licenciadas.


## Compatibilidade multiplataforma

O fluxo editorial é independente de fornecedor. O conteúdo principal está em `SKILL.md`; as pastas `.agents/skills/` e `.claude/skills/` são integrações de carregamento. As instruções científicas e editoriais devem permanecer equivalentes entre as cópias. O Codex detecta Skills de repositório em `.agents/skills`; o Claude Code utiliza `.claude/skills`. No ChatGPT, a instalação de Skills autónomas depende da aplicação Desktop; a distribuição no ChatGPT Web e móvel pode exigir empacotamento como plugin.
