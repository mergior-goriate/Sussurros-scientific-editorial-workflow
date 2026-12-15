# Sussurros do Saber — Scientific Editorial Workflow

Fluxo integrado e multiplataforma de investigação, pesquisa bibliográfica, redacção e revisão científica para o **Sussurros do Saber**.

O núcleo editorial é independente de plataforma e segue o formato aberto de Agent Skills. Pode ser utilizado no Claude Code, Codex e ChatGPT, respeitando as diferenças de instalação e carregamento de cada produto.

## Objectivos

- Planear a investigação antes da redacção.
- Localizar, avaliar e verificar fontes científicas e documentais.
- Confirmar a correspondência entre afirmações e referências.
- Organizar evidências, resultados divergentes e limitações.
- Produzir artigos científicos, notícias e reportagens com rigor.
- Verificar citações, DOI, imagens, licenças, metadados e ligações.
- Preparar conteúdos para publicação no portal Sussurros do Saber.

## Estrutura

```text
.
├── .agents/
│   └── skills/
│       └── sussurros-scientific-editorial-workflow/
│           ├── SKILL.md
│           ├── agents/openai.yaml
│           ├── references/
│           └── scripts/
├── .claude/
│   └── skills/
│       └── sussurros-scientific-editorial-workflow/
│           ├── SKILL.md
│           ├── references/
│           └── scripts/
├── docs/
│   ├── fluxo-editorial.md
│   ├── funcionalidades-avancadas.md
│   ├── prompt-artigo-cientifico-markdown.md
│   └── prompt-noticia-reportagem-cientifica.md
├── SKILL.md
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

- **`SKILL.md`** — versão principal e independente de plataforma.
- **`.agents/skills/...`** — pacote compatível com a descoberta de Skills pelo Codex e com o formato de Skills do ChatGPT.
- **`.claude/skills/...`** — localização de instalação para Claude Code.
- **`docs/`** — documentação, protocolos e prompts operacionais.

## Compatibilidade e instalação

### Codex

Para utilização ao nível do repositório, clone o projecto e mantenha a pasta `.agents/skills/sussurros-scientific-editorial-workflow/` na raiz do repositório. O Codex procura Skills de repositório em `.agents/skills`. Depois, invoque a Skill com `$sussurros-scientific-editorial-workflow` ou permita a selecção automática quando a tarefa corresponder à descrição.

### Claude Code

Clone o projecto e copie `.claude/skills/sussurros-scientific-editorial-workflow/` para a pasta `.claude/skills/` do projecto em que pretende trabalhar. O Claude Code poderá então descobrir a Skill nesse contexto.

### ChatGPT

Na aplicação ChatGPT Desktop, utilize a área **Skills** para instalar ou importar a pasta da Skill, de acordo com as opções disponíveis na versão instalada. A pasta `.agents/skills/` contém o formato comum `SKILL.md` e os recursos de apoio.

No ChatGPT Web e nas aplicações móveis, a utilização de Skills autónomas pode depender da distribuição através de um plugin. O repositório, por si só, não instala automaticamente a Skill nessas interfaces. Para uma distribuição mais ampla, será necessário preparar um pacote de plugin compatível.

### Outras ferramentas

O ficheiro principal `SKILL.md` pode ser adaptado a outros agentes que aceitem instruções Markdown ou o padrão Agent Skills. O carregamento automático, os caminhos e o suporte a ferramentas variam de produto para produto.

## Utilização

Ao iniciar uma tarefa, forneça o tema ou manuscrito e, quando relevante, indique:

- género do conteúdo;
- pergunta central e objectivo;
- público-alvo;
- idioma e variedade linguística;
- âmbito temporal ou geográfico;
- revista ou plataforma de destino;
- norma de citação;
- dados, documentos ou referências a considerar.

Se faltar um elemento que altere materialmente o trabalho, a Skill deve pedir esclarecimento. Quando for possível avançar, deve declarar pressupostos e limitações.

## Modos de execução

| Modo | Aplicação |
|---|---|
| A — Divulgação científica | Explicação fundamentada para público amplo. |
| B — Análise científica | Interpretação crítica e comparação de evidências. |
| C — Revisão de literatura | Síntese narrativa, integrativa, de escopo ou sistemática, conforme o método realizado. |
| D — Investigação original | Redacção baseada exclusivamente em dados e métodos reais. |
| E — Revisão de manuscrito | Diagnóstico e correcção de um texto existente. |
| F — Preparação para publicação | Adaptação às normas verificadas de uma revista ou plataforma. |
| G — Artigo científico em Markdown | Artigo aprofundado com citações, referências, elementos visuais e SEO. |
| H — Notícia e reportagem científica | Notícia, reportagem ou reportagem especial baseada em fontes verificáveis. |

## Integridade científica

Não inventar referências, autores, DOI, dados, resultados, métodos, aprovações éticas, entrevistas ou declarações. Distinguir resultados, hipóteses e interpretações, assinalar incertezas e evitar afirmações mais fortes do que a evidência permite.

A utilização da Skill não substitui a avaliação dos autores, a revisão por pares, a aprovação ética ou a decisão editorial. A responsabilidade pelo conteúdo submetido ou publicado permanece com os respectivos autores e responsáveis editoriais.

## Documentação

- [Fluxo editorial](docs/fluxo-editorial.md)
- [Manual principal da Skill](SKILL.md)
- [Funcionalidades avançadas](docs/funcionalidades-avancadas.md)
- [Prompt para artigo científico em Markdown](docs/prompt-artigo-cientifico-markdown.md)
- [Prompt para notícia e reportagem científica](docs/prompt-noticia-reportagem-cientifica.md)

## Capas dos artigos

O guia e o script de capas encontram-se nas pastas de recursos das versões Claude Code e Codex. Os comandos devem ser executados a partir da raiz do repositório, conforme o caminho da integração utilizada.

## Idioma e convenções

Por defeito, o material segue português de Moçambique e a ortografia anterior ao Acordo Ortográfico de 1990, conforme a orientação editorial do Sussurros do Saber. A norma pode ser alterada quando o público, a revista ou o utilizador o exigir.

## Contribuições e licença

Consulte [CONTRIBUTING.md](CONTRIBUTING.md) antes de propor alterações. O repositório é distribuído sob a licença MIT; veja [LICENSE](LICENSE).
