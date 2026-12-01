#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Comando «revisión»: genera el lote de revisión del autor y lo guarda en `revision/`.

Ejecuta los tres entregables —documento de lectura (compendio de autoría propia), sumario
de modificaciones y guía de cambios y pendientes— en `dist/` y copia los tres PDF
resultantes a `revision/` (directorio ignorado por Git salvo su `README.md`).

Uso: python3 -B scripts/edicion/empaquetar_revision.py
"""

from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifiesto import (  # noqa: E402
    DEFAULT_DIST_DIR,
    DEFAULT_MANIFIESTO,
    REPO_ROOT,
    cargar_manifiesto,
)


def _nombre_compendio() -> str:
    """Nombre del documento de lectura (compendio) de autoría propia, derivado de la versión."""
    raw = cargar_manifiesto(str(DEFAULT_MANIFIESTO)).obra.version
    clean = raw if raw.startswith("v") else f"v{raw}"
    return f"Critica_de_la_Razon_Mediatica_{clean}-propia.pdf"


def main() -> int:
    edicion = REPO_ROOT / "scripts" / "edicion"
    pasos = [
        ("Documento de lectura (compendio)", ["compilar_pdf.py", "--autoria", "propia"]),
        ("Sumario de modificaciones", ["sumario_modificaciones.py"]),
        ("Guía de cambios y pendientes", ["resumen_cambios_autor.py"]),
    ]
    for etiqueta, args in pasos:
        print(f"[revision] {etiqueta}…", flush=True)
        subprocess.run(
            [sys.executable, "-B", str(edicion / args[0]), *args[1:]],
            cwd=REPO_ROOT,
            check=True,
        )

    dist = DEFAULT_DIST_DIR
    revision = REPO_ROOT / "revision"
    revision.mkdir(parents=True, exist_ok=True)

    pdfs = [
        _nombre_compendio(),
        "sumario_modificaciones.pdf",
        "cambios_y_pendientes_autor.pdf",
    ]
    for nombre in pdfs:
        origen = dist / nombre
        if not origen.exists():
            print(f"[revision] ADVERTENCIA: no se encontró {origen}")
            continue
        shutil.copy2(origen, revision / nombre)
        print(f"[revision] copiado → revision/{nombre}")

    print("[revision] Lote de revisión listo en revision/ (3 PDFs).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
