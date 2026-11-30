#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Genera el sumario numérico de modificaciones (Markdown + PDF) para el autor.

Compara `libro/` contra el respaldo inmutable `respaldo_v1.0/` y agrega, de forma
dinámica (sin IDs ni títulos hardcodeados):

* Palabras, notas al pie y líneas intervenidas (totales y por capítulo).
* Erratas y correcciones de uniformidad documentadas en las fichas espejo (valores
  aproximados, indicados con `~`).
* Fuentes fichadas en `notas/fuentes/catalogo.yaml` y autores/obras en diálogo.

Salida: `dist/sumario_modificaciones.md` (fuente) y `dist/sumario_modificaciones.pdf`.
"""

from __future__ import annotations

import argparse
import re
import sys
from datetime import datetime
from pathlib import Path
from typing import List, Optional

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifiesto import (  # noqa: E402
    DEFAULT_DIST_DIR,
    DEFAULT_MANIFIESTO,
    REPO_ROOT,
    RESPALDO_MANIFIESTO,
    CapituloRef,
    cargar_manifiesto,
)
import fichas as F  # noqa: E402

_TITULO_OBRA = "Crítica de la Razón Mediática"


def _titulo_corto(cap: CapituloRef) -> str:
    t = cap.titulo
    if ":" in t:
        t = t.split(":", 1)[0].strip()
    return t if len(t) <= 52 else t[:49] + "…"


def _contar_fuentes() -> int:
    p = REPO_ROOT / "notas" / "fuentes" / "catalogo.yaml"
    if not p.exists():
        return 0
    data = yaml.safe_load(p.read_text(encoding="utf-8"))
    if isinstance(data, dict):
        return len(data.get("fuentes", []) or [])
    if isinstance(data, list):
        return len(data)
    return 0


def _construir_markdown() -> str:
    m_act = cargar_manifiesto(str(DEFAULT_MANIFIESTO))
    m_base = cargar_manifiesto(str(RESPALDO_MANIFIESTO))
    base_por_archivo = {c.archivo: c for c in m_base.capitulos}

    filas: List[str] = []
    modificados: List[CapituloRef] = []
    tot_pb = tot_pa = tot_nb = tot_na = tot_add = tot_del = 0
    n_erratas = n_tipografia = 0
    incorporaciones = 0
    autores: dict = {}  # nombre en minúsculas -> nombre mostrado (dedupe)

    for cap in m_act.capitulos:
        txt_act = cap.ruta.read_text(encoding="utf-8") if cap.ruta.exists() else ""
        pa = len(txt_act.split())
        na = len(re.findall(r"^\[\^[^\]]+\]:", txt_act, re.M))
        cb = base_por_archivo.get(cap.archivo)
        if cb:
            txt_base = cb.ruta.read_text(encoding="utf-8") if cb.ruta.exists() else ""
            pb = len(txt_base.split())
            nb = len(re.findall(r"^\[\^[^\]]+\]:", txt_base, re.M))
        else:
            txt_base = ""
            pb = nb = 0

        add, dele = F.lineas_cambiadas(txt_base, txt_act)
        tot_pb += pb
        tot_pa += pa
        tot_nb += nb
        tot_na += na
        tot_add += add
        tot_del += dele

        if txt_base != txt_act:
            modificados.append(cap)
            filas.append(
                f"| {cap.id} · {_titulo_corto(cap)} | {pb:,} → {pa:,} | +{pa - pb:,} | "
                f"{nb:,} → {na:,} | +{na - nb:,} |"
            )

            ficha = F.cargar_ficha(cap)
            if ficha is not None:
                texto_err = " ".join(ficha.erratas)
                n_erratas += texto_err.count("→")
                n_tipografia += len(
                    re.findall(r"Ibíd|Op\. cit\.|‹›|«»|comillas|encabezad", texto_err, re.I)
                )
                for f in ficha.fuentes:
                    incorporaciones += 1
                    m = re.search(r"\*\*([^*]+)\*\*", f)
                    if m:
                        nombre = m.group(1).strip().rstrip(": ").rstrip("-").strip()
                        autores.setdefault(nombre.lower(), nombre)

    delta_pal = tot_pa - tot_pb
    delta_notas = tot_na - tot_nb
    n_propia = sum(
        1 for c in m_act.capitulos if c.autoria == "propia" and c.estado == "en_revision"
    )
    n_nuevos = sum(1 for c in m_act.capitulos if c.archivo not in base_por_archivo)
    n_invitados = sum(1 for c in m_act.capitulos if c.autoria == "ajena")
    n_fuentes = _contar_fuentes()
    autores_lista = " · ".join(sorted(autores.values())) if autores else "—"

    fecha = datetime.now().strftime("%Y-%m-%d")

    return f"""---
title: "Sumario de Modificaciones"
subtitle: "{_TITULO_OBRA} — Segunda Edición"
date: "{fecha}"
lang: es
---

# Sumario de Modificaciones — Segunda Edición

**Obra:** *{_TITULO_OBRA}* (Juan Barreto Cipriani) · **Generado:** {fecha}

Este documento resume el trabajo editorial realizado sobre la Primera Edición (2006). Los
totales de **palabras**, **notas al pie** y **líneas** están calculados contra el respaldo
inmutable (`respaldo_v1.0/`); las cifras de **erratas** y **correcciones tipográficas**
(valores aproximados, indicados con `~`) provienen del registro documentado en las fichas
espejo (`notas/capitulos/`).

## 1. Resumen numérico global

| Indicador | Resultado |
| :--- | :--- |
| Capítulos de autoría propia editados | **{n_propia}** |
| Anexo editorial nuevo (*A1 — Relación de cambios*) | **{n_nuevos}** |
| Textos invitados conservados íntegros | **{n_invitados}** prólogos (+ sección Biardeau) |
| Palabras (2006 → actual) | **{tot_pb:,} → {tot_pa:,}** (+{delta_pal:,}) |
| Notas al pie (2006 → actual) | **{tot_nb:,} → {tot_na:,}** (+{delta_notas:,}) |
| Líneas de texto intervenidas | **{tot_add + tot_del:,}** (+{tot_add:,} añadidas · −{tot_del:,} ajustadas) |
| Erratas de grafía y tildes corregidas (heredadas de 2006) | **~{n_erratas}** |
| Correcciones de uniformidad tipográfica (comillas, *Ibíd.*, *Op. cit.*, encabezados, nombres) | **~{n_tipografia}** |
| Fuentes bibliográficas externas fichadas e indexadas | **{n_fuentes}** |
| Incorporaciones de fuentes en diálogo (registros en fichas) | **{incorporaciones}** |
| Capítulos con diferencias textuales (reportes de cambios) | **{len(modificados)}** |

## 2. Tipos de intervención realizada

- **Corrección de erratas de la imprenta de 2006:** glifos ausentes o rotos (p. ej. `S. i ek` → `S. Žižek`), grafías unificadas (`Masmediática` → `Massmediática`, `Gumis` → `Gomis`, `Foweler` → `Fowler`, `Lippman` → `Lippmann`) y tildes o palabras partidas.
- **Uniformidad tipográfica:** comillas `‹›` → `«»`, notas con `Ibíd.`, `Op. cit.` y punto final, y encabezados partidos unificados en un solo título.
- **Actualización bibliográfica (tejido híbrido):** incorporación de diálogos contemporáneos sin borrar el texto de 2006, con citas verificadas en estilo europeo.
- **Aparato crítico:** {delta_notas} nuevas notas al pie con fuentes contemporáneas; renumeración de notas temporales reservada para el cierre editorial.
- **Estructura:** reordenamiento del índice en `libro.yaml` (secciones `prologos_2006` y `apertura`) y nuevo Anexo editorial de cierre (`A1`).

## 3. Desglose por capítulo (palabras y notas al pie)

| Cap. | Palabras 2006 → actual | Δ palabras | Notas 2006 → actual | Δ notas |
| :--- | ---: | ---: | ---: | ---: |
{chr(10).join(filas)}
| **Total** | **{tot_pb:,} → {tot_pa:,}** | **+{delta_pal:,}** | **{tot_nb:,} → {tot_na:,}** | **+{delta_notas:,}** |

> Los capítulos `00`–`06` y `30`–`32` permanecen idénticos a 2006 y no se listan. El capítulo `29` conserva íntegra la sección de Javier Biardeau.

## 4. Fuentes contemporáneas en diálogo

{autores_lista}

*({n_fuentes} fuentes externas fichadas e indexadas en `notas/fuentes/catalogo.yaml`; {incorporaciones} incorporaciones de fuentes registradas en las fichas espejo.)*

*Documento de trabajo. Los entregables por capítulo (PDF + reporte) y el resumen de cambios y pendientes se encuentran en `dist/`.*
"""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Genera el sumario numérico de modificaciones (Markdown + PDF) en dist/."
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

    md = _construir_markdown()
    md_path = out_dir / "sumario_modificaciones.md"
    pdf_path = out_dir / "sumario_modificaciones.pdf"
    md_path.write_text(md, encoding="utf-8")
    F.md_a_pdf(md, pdf_path)

    try:
        rel = pdf_path.relative_to(REPO_ROOT)
    except ValueError:
        rel = pdf_path
    print(f"[OK] Sumario generado: {rel} (fuente: {md_path.name})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
