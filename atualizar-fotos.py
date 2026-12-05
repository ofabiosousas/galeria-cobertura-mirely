#!/usr/bin/env python3
"""
atualizar-fotos.py
==================
Lê automaticamente todas as imagens (.jpg, .jpeg, .png, .webp) da pasta `fotos/`
e gera/atualiza o arquivo `fotos.js` com `window.LISTA_FOTOS = [...]`.

Uso:
    python atualizar-fotos.py
"""

from __future__ import annotations

import json
import re
from pathlib import Path

EXTENSOES_VALIDAS = {".jpg", ".jpeg", ".png", ".webp"}


def chave_ordenacao_natural(nome: str) -> list[int | str]:
    """Ordena nomes de arquivos de forma natural (ex.: IMG_2 antes de IMG_10)."""
    return [int(p) if p.isdigit() else p.lower() for p in re.split(r"(\d+)", nome)]


def main() -> None:
    raiz = Path(__file__).resolve().parent
    pasta_fotos = raiz / "fotos"
    arquivo_saida = raiz / "fotos.js"

    if not pasta_fotos.exists():
        pasta_fotos.mkdir(parents=True, exist_ok=True)
        print(f"Pasta criada: {pasta_fotos}")

    arquivos = [
        item.name
        for item in pasta_fotos.iterdir()
        if item.is_file()
        and not item.name.startswith(".")
        and item.suffix.lower() in EXTENSOES_VALIDAS
    ]
    arquivos.sort(key=chave_ordenacao_natural)

    lista_formatada = json.dumps(arquivos, ensure_ascii=False, indent=2)
    conteudo = (
        "/**\n"
        " * Lista de fotos da galeria gerada automaticamente por atualizar-fotos.py\n"
        " * Coloque suas imagens na pasta fotos/ e execute: python atualizar-fotos.py\n"
        " */\n"
        f"window.LISTA_FOTOS = {lista_formatada};\n"
    )

    arquivo_saida.write_text(conteudo, encoding="utf-8")
    print(f"OK! {len(arquivos)} foto(s) listada(s) em: {arquivo_saida.name}")
    for nome in arquivos:
        print(f"  - {nome}")


if __name__ == "__main__":
    main()
