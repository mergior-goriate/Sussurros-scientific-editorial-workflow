"""Gerar um prompt de capa editorial a partir de um conceito e de uma cena."""

import argparse
from pathlib import Path


def non_empty_text(value):
    value = value.strip()
    if not value:
        raise argparse.ArgumentTypeError("Indique um texto não vazio.")
    return value


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--titulo", required=True, type=non_empty_text)
    parser.add_argument("--conceito", required=True, type=non_empty_text)
    parser.add_argument("--cena", required=True, type=non_empty_text)
    parser.add_argument(
        "--limite",
        type=non_empty_text,
        default="A imagem representa a ideia do artigo de forma conceptual.",
        help="Indicar uma inferência que a imagem não deve sugerir.",
    )
    brief = parser.parse_args()
    template_path = (
        Path(__file__).resolve().parent.parent / "references" / "prompt-capa-editorial.txt"
    )
    try:
        template = template_path.read_text(encoding="utf-8")
    except (OSError, UnicodeError) as error:
        parser.error(f"Não foi possível ler o modelo de prompt. {error}")
    print(template.format(**vars(brief)).rstrip())


if __name__ == "__main__":
    main()
