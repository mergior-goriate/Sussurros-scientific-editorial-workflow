# Capas editoriais do Sussurros do Saber

## Quando aplicar

Usar este guia para criar ou propor a imagem principal de um artigo. Ler o título, o resumo e a passagem que melhor sustenta a ideia visual. Se o utilizador pedir apenas a capa, trabalhar a partir do artigo e entregar a imagem separadamente. O pedido de um prompt exige apenas o prompt.

## Definir o conceito visual

1. Escrever a mensagem que o leitor deve reconhecer. Escolher uma cena ou metáfora directamente ligada a essa mensagem.
2. Descrever o elemento principal, a acção e o fundo. Indicar o pormenor científico que deve ser preservado e a inferência indevida que a imagem poderia sugerir.
3. Usar por defeito uma composição horizontal em 16:9, com o elemento principal na área central e espaço visual nas margens para o recorte em ecrãs pequenos. Manter a capa sem título, palavras, letras, números, logótipos ou marcas de água, salvo pedido específico.
4. Aplicar a linguagem visual do portal quando fizer sentido. Usar colagem editorial, recortes com textura de impressão, papel marfim, retícula discreta, azul-cobalto e vermelho vermelhão, com mostarda em pequenas áreas. Escolher a paleta e os materiais em função do assunto. Manter um ponto focal visível em miniatura.

| Tema | Cena | Limite científico |
|---|---|---|
| Causalidade na aprendizagem automática | Uma mão roda uma válvula de rega sobre parcelas agrícolas. Uma rede discreta de pontos remete para o modelo. | A cena representa uma intervenção. A disposição das parcelas não demonstra um efeito sobre a produtividade. |
| Espaço-tempo e informação quântica | Pares de pontos ligados convergem numa malha azul curva. | A transformação é uma metáfora da relação entre entrelaçamento e geometria. |
| Organoides cerebrais e computação | Um pequeno agregado de tecido sobre uma matriz de microeléctrodos. | O agregado deve ter a forma irregular de tecido em cultura. A montagem é conceptual. |
| Reprodutibilidade científica | Duas pipetas e placas de cultura em composições semelhantes, com marcas em disposições diferentes. | As marcas ilustram a divergência entre resultados. Não são medições de um estudo. |
| Incompletude de Gödel | Um retrato ilustrado ao lado de um circuito aberto e de um ponto isolado. | A interrupção representa uma afirmação independente num sistema. Não é um diagrama da demonstração. |

## Gerar, verificar e entregar

- Preparar um prompt com o modelo em [prompt-capa-editorial.txt](prompt-capa-editorial.txt) ou executar `python3 scripts/gerar_prompt_capa.py` a partir da pasta da skill. O script produz o prompt em texto no terminal. Para gerar a imagem, usar a ferramenta de criação de imagens disponível no ambiente. Se ela não estiver disponível, entregar o prompt e indicar o estado da imagem.
- Rever a composição em tamanho reduzido. Verificar o recorte, objectos deformados, semelhanças enganosas com imagens documentais e a presença de texto acidental. Corrigir os problemas antes de entregar.
- Entregar o ficheiro da imagem, um texto alternativo que descreva o que se vê e um crédito adequado. Usar «Ilustração editorial gerada com IA para o Sussurros do Saber» quando se aplicar. Para materiais externos usados na capa, verificar e indicar fonte, autor, licença e alterações.
- Manter a capa conceptual distinta de gráficos, mapas, micrografias e figuras científicas do artigo. Para esses elementos, usar dados ou fontes verificáveis e um método de representação adequado.
