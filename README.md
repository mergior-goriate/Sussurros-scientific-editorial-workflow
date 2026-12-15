# Sussurros do Saber — Scientific Editorial Workflow

Fluxo integrado de investigação, pesquisa bibliográfica, redacção e revisão científica para a produção de conteúdos do **Sussurros do Saber**.

Este repositório reúne uma Skill reutilizável e documentação editorial. O fluxo acompanha o trabalho desde a definição do tema até à verificação final e preparação para publicação. Abrange divulgação científica, análise, revisão de literatura, investigação original, revisão de manuscritos e preparação para publicação.

## Objectivos

- Planear a investigação antes da redacção.
- Localizar, avaliar e verificar fontes científicas e documentais.
- Confirmar a correspondência entre afirmações e referências.
- Organizar evidências, resultados divergentes e limitações.
- Redigir e rever textos com rigor científico e linguagem clara.
- Verificar citações, DOI, imagens, licenças, metadados e ligações.
- Preparar conteúdos para publicação no portal Sussurros do Saber.

## Estrutura

```text
.
├── .claude/
│   └── skills/
│       └── sussurros-scientific-editorial-workflow/
│           ├── SKILL.md
│           ├── references/
│           │   ├── capas-editoriais.md
│           │   └── prompt-capa-editorial.txt
│           └── scripts/
│               └── gerar_prompt_capa.py
├── docs/
│   └── fluxo-editorial.md
├── SKILL.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

- **`.claude/skills/sussurros-scientific-editorial-workflow/SKILL.md`** — instalação ao nível do projecto para Claude Code.
- **`SKILL.md`** — cópia autónoma da Skill para consulta e integração noutros ambientes compatíveis.
- **`docs/fluxo-editorial.md`** — visão operacional do processo editorial e critérios de qualidade.

## Instalação no Claude Code

1. Clone ou descarregue este repositório.
2. Copie `.claude/skills/sussurros-scientific-editorial-workflow/` para a pasta `.claude/skills/` do projecto onde pretende utilizar a Skill.
3. Abra esse projecto no Claude Code.
4. Peça uma tarefa editorial, por exemplo:

   > Usa a Skill sussurros-scientific-editorial-workflow para planear um artigo de divulgação científica sobre resistência bacteriana. Apresenta primeiro a pergunta editorial e a estratégia de pesquisa.

A Skill pode ser consultada e adaptada noutros assistentes que aceitem instruções em Markdown. O carregamento automático depende das funcionalidades de cada ferramenta.

## Utilização

Ao iniciar uma tarefa, forneça o tema ou manuscrito e, quando relevante, indique:

- género do artigo;
- pergunta central e objectivo;
- público-alvo;
- idioma e variedade linguística;
- âmbito temporal ou geográfico;
- revista ou plataforma de destino;
- norma de citação;
- dados, documentos ou referências que devem ser considerados.

Se faltar um elemento que altere materialmente o trabalho, a Skill deve pedir esclarecimento. Quando for possível avançar, deve declarar pressupostos e limitações.

## Capas dos artigos

O [guia de capas](.claude/skills/sussurros-scientific-editorial-workflow/references/capas-editoriais.md) reúne a direcção visual, exemplos e critérios de revisão das ilustrações principais do portal.

A partir da raiz do repositório, gere um prompt em texto com Python 3.

```sh
python3 .claude/skills/sussurros-scientific-editorial-workflow/scripts/gerar_prompt_capa.py \
  --titulo "O problema da causalidade na aprendizagem automática" \
  --conceito "Intervir muda as condições em que o resultado é observado." \
  --cena "Uma mão roda uma válvula de irrigação sobre campos cultivados." \
  --limite "A cena é conceptual e não mostra um efeito medido na colheita."
```

Use o prompt na ferramenta de geração de imagens disponível. O guia indica como rever a capa e preparar o texto alternativo e o crédito.

## Modos de execução

| Modo | Aplicação |
|---|---|
| A — Divulgação científica | Explicação fundamentada para público amplo. |
| B — Análise científica | Interpretação crítica e comparação de evidências. |
| C — Revisão de literatura | Síntese narrativa, integrativa, de escopo ou sistemática, conforme o método efectivamente realizado. |
| D — Investigação original | Redacção baseada exclusivamente em dados e métodos reais. |
| E — Revisão de manuscrito | Diagnóstico e correcção de um texto existente. |
| F — Preparação para publicação | Adaptação às normas verificadas de uma revista ou plataforma. |

## Integridade científica

Não se devem inventar referências, autores, DOI, dados, resultados, métodos, aprovações éticas ou declarações. A Skill deve distinguir resultados, hipóteses e interpretações, assinalar incertezas, verificar fontes e evitar afirmações mais fortes do que a evidência permite.

A utilização da Skill não substitui a avaliação dos autores, a revisão por pares, a aprovação ética ou a decisão editorial. A responsabilidade pelo conteúdo submetido ou publicado permanece com os respectivos autores e responsáveis editoriais.

## Documentação

Consulte o [fluxo editorial](docs/fluxo-editorial.md) e o [manual completo da Skill](SKILL.md).

## Idioma e convenções

Por defeito, o material segue português de Moçambique e a ortografia anterior ao Acordo Ortográfico de 1990, conforme a orientação editorial do Sussurros do Saber. A norma pode ser alterada quando o público, a revista ou o utilizador o exigir.

## Contribuições e licença

Consulte [CONTRIBUTING.md](CONTRIBUTING.md) antes de propor alterações. O repositório é distribuído sob a licença MIT; veja [LICENSE](LICENSE).


## Funcionalidades avançadas

A Skill inclui módulos opcionais para:
- encaminhamento da tarefa e planeamento proporcional;
- auditoria de referências, DOI e correspondência entre citações e afirmações;
- avaliação da força, consistência e aplicabilidade da evidência;
- preparação de revisões sistemáticas e de escopo;
- ética, autoria, conflitos de interesse e transparência na utilização de IA;
- reprodutibilidade de dados e análises computacionais;
- avaliação de revistas científicas e verificação de indexação;
- revisão por pares e resposta aos revisores;
- gestão de versões, correcções e actualizações pós-publicação;
- controlo de consistência entre texto, tabelas e figuras.

Os módulos são activados conforme a tarefa. A Skill não declara verificações, registos, aprovações ou procedimentos que não tenham sido efectivamente realizados.

Consulte [Funcionalidades avançadas](docs/funcionalidades-avancadas.md) para os protocolos operacionais.


## Modo de artigo científico em Markdown

A Skill inclui um modo específico para produzir artigos científicos aprofundados em ficheiro `.md`, com citações no texto, referências verificadas, metadados SEO, gráficos adequados aos dados e imagens de licença livre com atribuição confirmada. Consulte o [prompt operacional](docs/prompt-artigo-cientifico-markdown.md).



## Modo de notícia e reportagem científica

A Skill também permite produzir notícias científicas recentes, notícias de investigação e reportagens sobre ciência, tecnologia, ambiente, saúde e histórias humanas ligadas à investigação. O modo inclui verificação de actualidade, confirmação de fontes primárias e independentes, atribuição jornalística, imagens com licença confirmada, metadados SEO e entrega em Markdown. Consulte o [prompt operacional](docs/prompt-noticia-reportagem-cientifica.md).

