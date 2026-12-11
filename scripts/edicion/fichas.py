# -*- coding: utf-8 -*-
"""Módulo compartido para el empaquetado de revisión al autor (Segunda Edición).

Agrupa utilidades usadas por `sumario_modificaciones.py` y `resumen_cambios_autor.py`:

* Parseo de fichas espejo (`notas/capitulos/*.md`) → historial, pendientes, erratas y fuentes.
* Clasificación de diferencias (inserciones / correcciones / eliminaciones) legible.
* Conversión de Markdown a PDF vía `pandoc` + `xelatex`.

Robustez frente a cambios de estructura: lee `autoria`/`estado` desde `manifiesto.py` y
deriva los pendientes de la convención `- [ ]`/`- [x]` de las fichas; no hardcodea IDs
ni títulos de capítulos. Si cambia el formato de las fichas, solo se ajusta este módulo.
"""

from __future__ import annotations

import difflib
import re
import shutil
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, List, Optional, Tuple

sys.path.insert(0, str(Path(__file__).resolve().parent))
from manifiesto import REPO_ROOT, CapituloRef  # noqa: E402

DEFAULT_DIST = REPO_ROOT / "dist"

_PATRON_CHECK = re.compile(r"^\s*-\s*\[\s*([ xX])\s*\]\s+(.*)$")
_PATRON_HEAD = re.compile(r"^##\s+(.*)$")
_PATRON_PLACEHOLDER = re.compile(
    r"\(Añade aquí|\(Registra aquí|\(Pendiente de las primeras", re.IGNORECASE
)
# Ítems sin marcar pero resueltos/descartados por anotación en el texto.
_PATRON_DESCARTADO = re.compile(r"Descartad[oa]|→\s*\*?Hecho\*?|→\s*Resuelt[oa]", re.IGNORECASE)
# Ítems de ruido técnico que no deben aparecer en los entregables al autor:
# renumeración de notas temporales (se reserva al cierre) y "en espera de revisión".
_PATRON_RUIDO_AUTOR = re.compile(
    r"IDs?\s+temporal(?:es)?.*renumerar|en espera de revisión del autor",
    re.IGNORECASE,
)


@dataclass
class FichaDatos:
    """Contenido estructurado de una ficha espejo."""

    archivo: str
    secciones: Dict[str, List[str]]
    historial: List[str]
    erratas: List[str]
    fuentes: List[str]
    pendientes: List[str]


def _ruta_ficha(cap: CapituloRef) -> Path:
    return REPO_ROOT / "notas" / "capitulos" / cap.archivo


def _seccion(secciones: Dict[str, List[str]], *claves: str) -> List[str]:
    """Devuelve las líneas de la primera sección cuyo título contiene alguna clave."""
    for heading, lines in secciones.items():
        hl = heading.lower()
        if any(k.lower() in hl for k in claves):
            return lines
    return []


def _items_marcados(lines: List[str], hecho: bool) -> List[str]:
    """Devuelve el texto de los ítems de checklist `- [x]` (hecho) o `- [ ]` (pendiente)."""
    out: List[str] = []
    for ln in lines:
        m = _PATRON_CHECK.match(ln)
        if not m:
            continue
        es_hecho = m.group(1).lower() == "x"
        if es_hecho != hecho:
            continue
        texto = m.group(2).strip()
        if texto:
            out.append(texto)
    return out


def cargar_ficha(cap: CapituloRef) -> Optional[FichaDatos]:
    """Lee y estructura la ficha espejo de un capítulo, o `None` si no existe."""
    p = _ruta_ficha(cap)
    if not p.exists():
        return None
    texto = p.read_text(encoding="utf-8")

    secciones: Dict[str, List[str]] = {}
    actual: Optional[str] = None
    for ln in texto.splitlines():
        m = _PATRON_HEAD.match(ln)
        if m:
            actual = m.group(1).strip()
            secciones[actual] = []
        elif actual is not None:
            secciones[actual].append(ln)

    obs = _seccion(secciones, "observaciones del autor", "observaciones")
    historial = _items_marcados(obs, hecho=True)

    err = _seccion(secciones, "erratas", "omisiones heredadas")
    erratas = _items_marcados(err, hecho=True)

    aut = _seccion(secciones, "autores, citas", "autores de diálogo", "banco verificado", "banco aplicado")
    fuentes = _items_marcados(aut, hecho=True)

    pendientes: List[str] = []
    for _heading, lines in secciones.items():
        for it in _items_marcados(lines, hecho=False):
            if (
                _PATRON_PLACEHOLDER.search(it)
                or _PATRON_DESCARTADO.search(it)
                or _PATRON_RUIDO_AUTOR.search(it)
            ):
                continue
            pendientes.append(it)

    return FichaDatos(
        archivo=cap.archivo,
        secciones=secciones,
        historial=historial,
        erratas=erratas,
        fuentes=fuentes,
        pendientes=pendientes,
    )


# --- Formato y presentación --------------------------------------------------

def a_plano(texto: str) -> str:
    """Elimina el formato inline de Markdown para una presentación legible."""
    t = re.sub(r"\[\^[^\]]+\]", "", texto)            # llamadas a nota al pie
    t = re.sub(r"`+", "", t)                           # comillas de código (incluidas las vacías)
    t = re.sub(r"\*\*\*([^*]+)\*\*\*", r"\1", t)
    t = re.sub(r"\*\*([^*]+)\*\*", r"\1", t)
    t = re.sub(r"\*([^*]+)\*", r"\1", t)
    t = re.sub(r"^#+\s*", "", t)                       # encabezados
    return t.strip()


# Referencia interna al reporte de diff (`dist/cambios_cap_*.md`), de uso exclusivo del
# agente: se elimina de los entregables para el autor, que ya recibe el texto íntegro en
# el documento de lectura (compendio).
_PATRON_DIFF_INTERNO = re.compile(
    r"\s+y\s+(?:reporte(?:\s+comparativo)?(?:\s+en)?|generado)\s+dist/cambios_cap_[A-Za-z0-9_-]+\.md"
)
# Referencia interna al PDF de revisión del capítulo (`dist/cap_*.pdf`), que aparece al
# cierre de los historiales ("compilación de dist/cap_X.pdf (N págs., …)") y se elimina del
# entregable al autor (que ya recibe el texto íntegro en el documento de lectura).
_PATRON_CAP_PDF = re.compile(
    r"[.,]\s*(?:PDF|compilación(?:\s+limpia)?\s+(?:de|en)|compilad[oa]\s+en)\s+"
    r"dist/cap_[A-Za-z0-9_-]+\.pdf"
    r"(?:\s*\([^)]*\))?"
    r"\.?"
)


def _limpiar_puntuacion(t: str) -> str:
    """Elimina los artefactos de puntuación que dejan las llamadas a nota retiradas.

    Al quitar `[^id]` de las descripciones de las fichas quedan restos como ` :`,
    `( )`, cadenas de comas vacías o `— :`. Estas reglas los sanean sin tocar
    la puntuación legítima del texto.
    """
    t = re.sub(r"\s*—\s*:\s*", " — ", t)              # "— :" huérfano tras raya
    t = re.sub(r"(?:,\s*)+,", ",", t)                 # ", , ," → ","
    t = re.sub(r",\s*y(?=\s*[,.;:)])", "", t)         # ", y" huérfano (lista vaciada)
    t = re.sub(r"[:;,]\s*([.;:)])", r"\1", t)         # ":"/";"/"," antes de puntuación
    t = re.sub(r"\(\s*[y,;:]*\s*\)", "", t)           # paréntesis vaciados ( ), (y), (,)
    t = re.sub(r"\(\s+", "(", t)                      # espacio tras apertura de paréntesis
    t = re.sub(r"\s+([,.;:!?)])", r"\1", t)           # espacio antes de puntuación
    return re.sub(r"\s{2,}", " ", t).strip()


def a_autor(texto: str) -> str:
    """Limpia un texto para el autor: formato inline + sin referencias internas (diffs y PDFs)."""
    t = a_plano(texto)
    t = _PATRON_DIFF_INTERNO.sub("", t)
    t = _PATRON_CAP_PDF.sub(".", t)
    return _limpiar_puntuacion(t)


def bloques_diff(txt_base: str, txt_act: str) -> Tuple[List[List[str]], List[List[str]]]:
    """Devuelve `(bloques_añadidos, bloques_eliminados)` como listas de bloques de líneas.

    Todo el texto nuevo (inserciones y el lado nuevo de las sustituciones) va a
    `bloques_añadidos`; todo el texto quitado, a `bloques_eliminados`.
    """
    base = txt_base.splitlines()
    act = txt_act.splitlines()
    sm = difflib.SequenceMatcher(None, base, act)
    ins: List[List[str]] = []
    dele: List[List[str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        if tag == "insert":
            ins.append(act[j1:j2])
        elif tag == "delete":
            dele.append(base[i1:i2])
        else:  # replace
            dele.append(base[i1:i2])
            ins.append(act[j1:j2])
    return ins, dele


def lineas_cambiadas(txt_base: str, txt_act: str) -> Tuple[int, int]:
    """Devuelve `(líneas añadidas, líneas eliminadas)` entre base y actual."""
    base = txt_base.splitlines()
    act = txt_act.splitlines()
    sm = difflib.SequenceMatcher(None, base, act)
    add = dele = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "replace":
            dele += i2 - i1
            add += j2 - j1
        elif tag == "delete":
            dele += i2 - i1
        elif tag == "insert":
            add += j2 - j1
    return add, dele


# --- Conversión a PDF --------------------------------------------------------

# Fuentes preferidas para los entregables de lectura del autor, en orden de preferencia:
# se elige la primera que esté instalada (vía fontconfig). Son tipografías de trazo firme
# y legible, frente a la delgadez de Latin Modern que cansa la vista.
_FUENTES_LECTURA = (
    "Charis SIL",        # serif diseñada para legibilidad (similar a Charter)
    "Bitstream Charter", # serif robusta, legible a cuerpo pequeño
    "Liberation Serif",  # serif (Times), trazos más firmes que Latin Modern
    "Caladea",           # serif (Cambria)
    "Carlito",           # sans (Calibri)
    "DejaVu Serif",
    "Lato",
    "DejaVu Sans",
)


def _fuente_lectura() -> Optional[str]:
    """Devuelve la primera fuente legible disponible, o `None` si no hay ninguna."""
    try:
        out = subprocess.run(
            ["fc-list", ":", "family"], capture_output=True, text=True, check=True
        ).stdout
    except (FileNotFoundError, subprocess.CalledProcessError):
        return None
    familias = {ln.strip() for ln in out.splitlines()}
    for nombre in _FUENTES_LECTURA:
        if nombre in familias:
            return nombre
    return None


def md_a_pdf(texto_md: str, ruta_pdf: Path) -> Path:
    """Convierte un Markdown a PDF vía `pandoc` + `xelatex` (o `pdflatex`)."""
    pandoc = shutil.which("pandoc")
    if not pandoc:
        raise RuntimeError("No se encontró 'pandoc'; no se puede generar el PDF.")
    engine = "xelatex" if shutil.which("xelatex") else "pdflatex"

    ruta_pdf = ruta_pdf.resolve()
    ruta_pdf.parent.mkdir(parents=True, exist_ok=True)

    with tempfile.NamedTemporaryFile("w", suffix=".md", encoding="utf-8", delete=False) as f:
        f.write(texto_md)
        tmp = Path(f.name)
    try:
        cmd = [
            pandoc,
            str(tmp),
            "-o",
            str(ruta_pdf),
            "--pdf-engine",
            engine,
            "-V",
            "geometry:margin=2cm",
            "-V",
            "fontsize=11pt",
            "-V",
            "lang=es",
        ]
        if engine == "xelatex":
            fuente = _fuente_lectura()
            if fuente:
                cmd += ["-V", f"mainfont:{fuente}"]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
    finally:
        tmp.unlink(missing_ok=True)
    return ruta_pdf
