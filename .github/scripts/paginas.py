#!/usr/bin/env python3
"""Escribe paginas.json para un libro ya convertido a imágenes.

Uso: paginas.py <carpeta-del-libro> <url-base-de-pages>
"""
import json
import os
import sys


def main() -> None:
    destino = sys.argv[1]
    base = sys.argv[2].rstrip("/")
    nombre = os.path.basename(destino.rstrip("/"))

    paginas = sorted(
        (f for f in os.listdir(destino)
         if f.startswith("pagina-") and f.endswith(".jpg")),
        key=lambda f: int("".join(c for c in f if c.isdigit()) or 0),
    )

    datos = {
        "paginas": [f"{base}/libros/{nombre}/{p}" for p in paginas],
        "portada": f"{base}/libros/{nombre}/portada.jpg",
    }

    with open(os.path.join(destino, "paginas.json"), "w", encoding="utf-8") as fh:
        json.dump(datos, fh, ensure_ascii=False, indent=2)
        fh.write("\n")

    print(f"{len(paginas)} páginas")


if __name__ == "__main__":
    main()
