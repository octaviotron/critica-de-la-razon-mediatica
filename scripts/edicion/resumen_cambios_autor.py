#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el resumen unificado de cambios y pendientes por capítulo (Markdown + PDF).

Para cada capítulo de autoría propia con `estado: en_revision` (es decir, con cambios
pendientes de revisión del autor), emite en un **único** documento una **guía** —sin
repetir el texto del libro, que ya viaja íntegro en el documento de lectura—:

* Historial de cambios (entradas fechadas de la ficha espejo).
* Erratas y correcciones documentadas.
* Fuentes incorporadas en diálogo.
* Pendientes por aprobar.

Antes de procesar cada capítulo se asegura de que exista su reporte de diff en
`dist/cambios_cap_<archivo>.md` (registro técnico interno del agente); si falta, lo
regenera invocando la lógica de `reporte_cambios.py`.

Salida: `dist/cambios_y_pendientes_autor.md` (fuente) y `.pdf`.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifiesto import (  # noqa: E402
    DEFAULT_DIST_DIR,
    DEFAULT_MANIFIESTO,
    REPO_ROOT,
    RESPALDO_MANIFIESTO,
    CapituloRef,
    cargar_manifiesto,
)
from reporte_cambios import comparar_capitulo_unico  # noqa: E402
import fichas as F  # noqa: E402


def _asegurar_diff(cap: CapituloRef, out_dir: Path) -> Path:
    """Garantiza que exista `dist/cambios_cap_<archivo>.md`; si no, lo regenera."""
    stem = Path(cap.archivo).stem
    destino = out_dir / f"cambios_cap_{stem}.md"
    if not destino.exists():
        contenido = comparar_capitulo_unico(
            str(RESPALDO_MANIFIESTO), str(DEFAULT_MANIFIESTO), cap.id, incluir_diffs=True
        )
        destino.parent.mkdir(parents=True, exist_ok=True)
        destino.write_text(contenido, encoding="utf-8")
    return destino


def _nombre_compendio(manifiesto) -> str:
    """Nombre del documento de lectura (compendio) de autoría propia, derivado de la versión."""
    raw = manifiesto.obra.version
    clean = raw if raw.startswith("v") else f"v{raw}"
    return f"Critica_de_la_Razon_Mediatica_{clean}-propia.pdf"


def _etiqueta_parte(cap: CapituloRef) -> str:
    """Etiqueta de «parte» para el encabezado: número para las seis partes, nombre para el resto."""
    sid = cap.seccion_id
    m = re.match(r"parte_(\d+)", sid)
    if m:
        return m.group(1)
    if sid == "apertura":
        return "Apertura"
    if sid == "cierre":
        return "Cierre"
    return sid


def _etiqueta_capitulo(cap: CapituloRef) -> str:
    """Encabezado legible «parte - capitulo - titulo» (p. ej. «1 - capitulo 10 - Ensayo III: …»)."""
    num = cap.id.lstrip("0") if cap.id.isdigit() else cap.id
    return f"{_etiqueta_parte(cap)} - capitulo {num} - {cap.titulo}"


def _seccion_capitulo(cap: CapituloRef, txt_base: str, txt_act: str) -> str:
    ficha = F.cargar_ficha(cap)

    pa, pb = len(txt_act.split()), len(txt_base.split())
    na = len(re.findall(r"^\[\^[^\]]+\]:", txt_act, re.M))
    nb = len(re.findall(r"^\[\^[^\]]+\]:", txt_base, re.M))
    add, dele = F.lineas_cambiadas(txt_base, txt_act)

    lineas = [f"## {_etiqueta_capitulo(cap)}", ""]
    lineas.append(
        f"**Palabras:** {pb:,} → {pa:,} (+{pa - pb:,}) · **Notas:** {nb:,} → {na:,} "
        f"(+{na - nb:,}) · **Líneas:** +{add:,} / −{dele:,}"
    )
    lineas.append("")

    if ficha and ficha.historial:
        lineas.append("### Historial de cambios")
        for h in ficha.historial:
            lineas.append("- " + F.a_autor(h))
        lineas.append("")

    if ficha and ficha.erratas:
        lineas.append("### Erratas y correcciones")
        for e in ficha.erratas:
            lineas.append("- " + F.a_autor(e))
        lineas.append("")

    if ficha and ficha.fuentes:
        lineas.append("### Fuentes incorporadas en diálogo")
        for f in ficha.fuentes:
            lineas.append("- " + F.a_autor(f))
        lineas.append("")

    if ficha and ficha.pendientes:
        lineas.append("### Pendientes por aprobar")
        for p in ficha.pendientes:
            lineas.append("- [ ] " + F.a_autor(p))
        lineas.append("")

    return "\n".join(lineas)


def _construir_markdown(out_dir: Path) -> str:
    m_act = cargar_manifiesto(str(DEFAULT_MANIFIESTO))
    m_base = cargar_manifiesto(str(RESPALDO_MANIFIESTO))
    base_por_archivo = {c.archivo: c for c in m_base.capitulos}

    objetivos = [c for c in m_act.capitulos if c.autoria == "propia" and c.estado == "en_revision"]
    compendio = _nombre_compendio(m_act)

    cuerpo = []
    for cap in objetivos:
        txt_act = cap.ruta.read_text(encoding="utf-8") if cap.ruta.exists() else ""
        cb = base_por_archivo.get(cap.archivo)
        txt_base = cb.ruta.read_text(encoding="utf-8") if cb else ""
        _asegurar_diff(cap, out_dir)
        cuerpo.append(_seccion_capitulo(cap, txt_base, txt_act))

    fecha = datetime.now().strftime("%Y-%m-%d")
    n = len(objetivos)

    return f"""---
title: "Cambios y Pendientes para el Autor"
subtitle: "Crítica de la Razón Mediática — Segunda Edición"
date: "{fecha}"
lang: es
---

# Cambios y Pendientes para el Autor

**Generado:** {fecha} · **Capítulos con cambios pendientes de revisión:** {n}

Este documento es una **guía** que no repite el texto del libro: reúne, por capítulo, el
**historial de cambios**, las **erratas corregidas**, las **fuentes en diálogo** y los
**pendientes por aprobar**. El texto completo y actualizado se lee en el documento de
lectura ({compendio}).

---

{chr(10).join(("\n---\n\n" + s) for s in cuerpo)}

---

*Documento de trabajo. Los totales globales se encuentran en `dist/sumario_modificaciones.pdf`.*
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Genera el resumen unificado de cambios y pendientes (Markdown + PDF) en dist/."
    )
    parser.add_argument(
        "--salida",
        default=None,
        help="Directorio de salida (por defecto: dist/)",
    )
    args = parser.parse_args()

    out_dir = Path(args.salida) if args.salida else DEFAULT_DIST_DIR
    if not out_dir.is_absolute():
        out_dir = (REPO_ROOT / out_dir).resolve()
    out_dir.mkdir(parents=True, exist_ok=True)

    md = _construir_markdown(out_dir)
    md_path = out_dir / "cambios_y_pendientes_autor.md"
    pdf_path = out_dir / "cambios_y_pendientes_autor.pdf"
    md_path.write_text(md, encoding="utf-8")
    F.md_a_pdf(md, pdf_path)

    try:
        rel = pdf_path.relative_to(REPO_ROOT)
    except ValueError:
        rel = pdf_path
    print(f"[OK] Resumen de cambios y pendientes generado: {rel} (fuente: {md_path.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
