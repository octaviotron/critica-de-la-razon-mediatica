---
name: empaquetar-revision
description: >-
  Usar cuando el usuario pida preparar, empaquetar o exportar el lote de revisión
  para el autor de la Segunda Edición (documento de lectura con los capítulos de
  autoría propia, sumario numérico de modificaciones y guía de cambios y pendientes
  por capítulo), o pida el comando «revisión» (lote completo + copia a `revision/`),
  al cierre de cada ronda de revisión.
---

# Procedimiento: Empaquetar el Lote de Revisión para el Autor

Genera, en `dist/`, los **tres entregables** que acompañan cada ronda de revisión de Juan Barreto. Es un proceso de **solo lectura** sobre `libro/` y `notas/`: no modifica capítulos ni fichas; solo regenera entregables.

> **Criterio dinámico (sin listas fijas):** todo se deriva de `libro.yaml` — el documento de lectura usa `autoria: propia`; la guía de cambios usa `autoria: propia` **y** `estado: en_revision` (capítulos con cambios aún no aprobados). Al aprobar un capítulo, sale solo de la guía; al re-editarlo, vuelve a entrar. Si el cierre/maquetado cambia la clasificación, se ajusta en `SSOT/flujo_editorial_segunda_edicion.md` §1.1 y en `scripts/edicion/manifiesto.py`, sin tocar este procedimiento.

---

## 0. Comando «revisión» (lote completo + copia a `revision/`)

```bash
python3 -B scripts/edicion/empaquetar_revision.py
```

- Ejecuta los pasos 1–3 **y copia automáticamente sus tres PDFs a `revision/`** (ignorado por Git salvo su `README.md`).
- Es el comando que activa el usuario con la palabra *«revisión»*. Los pasos 1–3 quedan como referencia para generar los entregables **por separado** (solo en `dist/`, sin copiar).

## 1. Documento de lectura (capítulos de autoría propia)

```bash
python3 -B scripts/edicion/compilar_pdf.py --autoria propia
```

- Genera `dist/Critica_de_la_Razon_Mediatica_<version>-propia.pdf` (solo los 23 capítulos de voz propia: `07`–`29`; excluye prólogos, preliminares, aparato crítico y anexo `A1`).
- Para otro lote: `--autoria ajena|aparato|preliminares`.

## 2. Sumario numérico de modificaciones

```bash
python3 -B scripts/edicion/sumario_modificaciones.py
```

- Genera `dist/sumario_modificaciones.pdf` (+ fuente `.md`): palabras, notas al pie y líneas (contra `respaldo_v1.0/`), erratas y correcciones tipográficas (aproximadas, `~`), fuentes fichadas e incorporaciones en diálogo.

## 3. Resumen unificado de cambios y pendientes (guía)

```bash
python3 -B scripts/edicion/resumen_cambios_autor.py
```

- Genera `dist/cambios_y_pendientes_autor.pdf` (+ fuente `.md`): por capítulo, encabezado legible **«parte - capitulo - titulo»** (p. ej. `1 - capitulo 10 - Ensayo III: …`), **historial de cambios** (entradas fechadas, sin nombres de archivo internos `dist/cap_*.pdf`), **erratas corregidas**, **fuentes en diálogo** y **pendientes por aprobar**.
- Los pendientes se filtran en `scripts/edicion/fichas.py`: se omiten los ítems de ruido técnico («IDs temporales por renumerar al cierre» y «En espera de revisión del autor»), además de los descartados y placeholders. El texto completo y actualizado viaja íntegro en el documento de lectura (compendio), por lo que la guía **no** repite texto ni incluye sección de «texto nuevo/modificado».
- El script se asegura de que exista el reporte de diff interno `dist/cambios_cap_<archivo>.md` de cada capítulo (registro técnico del agente); **si falta, lo regenera** con la lógica de `reporte_cambios.py`.

## 4. Guardado adicional bajo pedido (`revision/`)

El comando *«revisión»* (paso 0) ya copia automáticamente los tres PDFs del lote a `revision/`.
Para archivos **adicionales**, **preguntar al usuario** si desea guardar también una copia en
[`revision/`](../../../revision/) (ignorado por Git) de:

- los **PDFs de consulta por capítulo** (`cap_*.pdf`), y/o
- los **reportes de diff internos** (`cambios_cap_*.md`).

Si lo pide:
1. Crear el directorio si no existe (`mkdir -p revision/`).
2. Copiar allí los archivos solicitados.
3. Recordar que `revision/` está ignorado por Git (no se versiona; no entra en `commit` ni `push`).

## 5. Cierre del turno

1. Reportar al usuario las rutas de los tres PDF en `dist/` (y en `revision/`, si aplicó) y un conteo breve (cuántos capítulos incluyó el lote y cuántos pendientes por aprobar detectó).
2. No ejecutar `git commit` ni `git push` sin instrucción expresa (regla `AGENTS.md` §5.5–§5.7). Los entregables viven en `dist/` (y `revision/`), ignorados por Git.
3. Si el usuario pidió "actualizar repo", seguir `AGENTS.md` §5.7 (commits separados por tarea).

---

## Robustez ante cambios futuros

- **Sin IDs ni títulos hardcodeados:** los criterios se leen de `autoria`/`estado` en `libro.yaml` vía `manifiesto.py`.
- **Pendientes derivados de las fichas:** el módulo compartido `scripts/edicion/fichas.py` extrae contexto/erratas/fuentes/pendientes de la convención `- [ ]`/`- [x]` de `notas/capitulos/*.md`. Si cambia el formato de las fichas, se ajusta solo `fichas.py`.
- **Separación datos → presentación:** los scripts generan Markdown (auditable) y convierten a PDF con `pandoc` + `xelatex` (`fichas.md_a_pdf`). Si el cierre pasa a la maqueta `LuaLaTeX`, se sustituye solo ese paso final.
- **Todo regenerable:** re-ejecutar el procedimiento reconstruye los tres entregables desde la fuente, sin estado manual.
