# Notas — `20_parte4_ensayo_4.md`

**Capítulo:** `20` — Ensayo IV: Entonces lo mediático: Manual para ver TV  
**Sección:** Cuarta Parte: Subjetividad, dispositivos y mass-media  
**Archivo editable:** [`libro/20_parte4_ensayo_4.md`](../../libro/20_parte4_ensayo_4.md) | **Extensión base (2006):** 1,084 palabras (folios 373–377)  
**Notas globales:** [`notas/NOTAS.md`](../NOTAS.md)

---

## Enfoque actual del capítulo (base 2006)
*Entonces lo mediático: Manual para ver TV* (epígrafe de T. Adorno). Texto breve y directo estructurado en **40 puntos numerados** que condensan las operaciones de superficie de los mass-media:
* **Puntos 1–15:** ritualización cotidiana, recorte-montaje, actualidad como valor universal y fabricación del «hecho» (Tuchman, Gomis).
* **Punto 16:** metáfora del «supermercado de autoservicio» como mosaico espacial-temporal de oferta preestablecida.
* **Puntos 17–32:** audiencias, marketing, disolución de la historia en presente difuso, fragmentación, *servidumbre técnica* del montaje y empaquetado noticioso (Altheide, Parsons, McLuhan, Lippmann).
* **Puntos 33–39:** lógica espectacular, voz ubicua, asimilación de anomias, agenda (*no qué pensar, sino sobre qué*) y codificación ideológica del registro (Durkheim, Fowler).
* **Punto 40 (cierre):** tesis final sobre la **asimetría estructural de la mediática**, compensada únicamente por la producción de una **subjetividad múltiple**.

## Plan de intervención editorial (edición híbrida — aplicado en borrador `en_revision`)

### Fase A — Encabezados y limpieza
1. **Encabezado:** `# IV. Entonces lo mediático: Manual para ver TV` → `# Ensayo IV: Entonces lo mediático: Manual para ver TV`.
2. **Nota `[^3]`** (punto 34): añadir marcador de referencia omitida en 2006 (`[VERIFICAR REFERENCIA]`).
3. **Punto 21:** `ellos la extensión` → `la extensión`.
4. **Punto 30:** `Lippman` → `Lippmann`; **punto 35:** `Durkeim` → `Durkheim`.
5. **Notas `[^1]`/`[^4]`:** `Gumis` → `Gomis`; **nota `[^5]`:** `Foweler` → `Fowler`.

### Fase B — Adenda espejo (decisión pendiente del autor)
6. **Añadir sección espejo** tras el punto 40: `### Manual mínimo para habitar pantallas, redes y algoritmos` con ~12 tesis (41–52) que trasladan el manual a las plataformas/feed/scroll. Con 2 notas sobrias: `[^olmedo]` (plataformización) y `[^sadin]` (*La vie spectrale*, fijación de los cuerpos). *(Enfoque (a) «adenda espejo», a confirmar por Juan Barreto — se documenta en `notas/NOTAS.md` §5.)*

### Fase C — Validación y entrega
7. `validar_libro.py --capitulo 20` → `0` errores, PDF + `--incluir-diffs`, `estado: "en_revision"`, resumen.

## Sugerencias de actualización y ampliación
- [ ] **Criterio estratégico (ensayo más breve del libro y cierre de la Cuarta Parte):**
  * Con `1,080` palabras (`40` tesis numeradas), es una intervención ágil y de altísimo impacto que permite tender el puente directo desde el televisor doméstico hacia las pantallas móviles, redes y sistemas de recomendación, despejando además una de las `5` advertencias heredadas restantes del validador (la llamada sin definición `[^3]` del punto 34).
  * **Nota sobre fuentes y sintaxis:** Aunque en `notas/fuentes/catalogo.yaml` no tiene fuentes asignadas por defecto, puede dialogar de forma sobria (2–3 notas precisas sin recargar el tono aforístico del manual) con **Éric Sadin** (*La vie spectrale* / fijación de los cuerpos a la pantalla móvil), **Kingsley L. Dennis** (contexto conceptual post-televisivo) o **Raul Anthony Olmedo Neri** (plataformización), cuidando no duplicar los desarrollos extensos de Han, Varoufakis y Fisher ya presentes en `07`, `08` y `23`. Mantener obligatoriamente **una línea en blanco entre cada punto numerado** (`SSOT/guia_estilo_editorial.md` §1.4) para que PangoCairo no agrupe los ítems.
- [ ] Decidir con el autor entre dos enfoques: (a) conservar íntegros los 40 puntos originales como *Manual para ver TV* y añadir una adenda/segunda sección espejo breve (p. ej. 10–15 tesis: *«Manual mínimo para habitar pantallas, redes y algoritmos»*), o (b) intercalar puentes contemporáneos dentro del dispositivo enumerativo.
- [ ] En el **punto 16** («supermercado de autoservicio»): contrastar esa imagen televisiva con el *feed* algorítmico actual, donde el usuario ya ni siquiera «escoge» en el anaquel sino que la plataforma predice y sirve preventivamente el estímulo.
- [ ] En los **puntos 20–32** (disolución de la historia, fragmentación y *servidumbre técnica*): conectar con el *scroll* infinito, la micro-segmentación temporal y la arquitectura de captura atencional en la pantalla de bolsillo (**Kingsley L. Dennis** / **Éric Sadin**).
- [ ] En el **punto 40** (cierre sobre la asimetría mediática y la «subjetividad múltiple»): profundizar cómo la asimetría se vuelve hoy radicalmente algorítmica y qué significa producir subjetividad múltiple frente a las plataformas antes de entrar en la Quinta Parte (`21`).

## Erratas y detalles técnicos heredados de 2006
- [x] Reconstruir el formato de los 40 puntos numerados, corregir el corte `desplaza-mientos` del punto 1, unificar el encabezado y trasladar las notas `[^1]`, `[^2]`, `[^4]` y `[^5]` desde bloques `>` a definiciones Markdown al pie.
- [ ] Verificar con el autor la referencia bibliográfica faltante de la nota **`[^3]`** (punto 34): se añadió un marcador de referencia omitida en 2006 (`[^3]: [Referencia bibliográfica omitida…]`); **por completar con el autor**.
- [x] Revisar y confirmar erratas menores: Punto 21 `ellos la extensión` → `la extensión`; Punto 30 `Lippman` → `Lippmann`; Punto 35 `Durkeim` → `Durkheim`; Notas `[^1]`/`[^4]` `Gumis` → `Gomis`; Nota `[^5]` `Foweler` → `Fowler`.
- [x] **Encabezado unificado:** `# Ensayo IV: Entonces lo mediático: Manual para ver TV`.

## Autores, citas o frases adicionales por incluir
- [x] **R. A. Olmedo Neri** — `[^olmedo]`: *La plataformización como objeto de estudio comunicacional*, CLACSO, 2026, p. 1 (tesis 42).
- [x] **É. Sadin** — `[^sadin]`: *La vie spectrale*, «capitalismo de la fijación de los cuerpos» (p. 58 [PDF], `[trad. propia]`; tesis 49).

## Pendientes de verificación (resolver antes de `estado: aprobado`)
- [ ] **IDs temporales por renumerar al cierre:** `[^olmedo]`, `[^sadin]`.
- [ ] **Nota `[^3]` (punto 34):** referencia bibliográfica omitida en 2006 — por completar con el autor (se dejó marcador).
- [ ] **Decisión editorial (adenda espejo vs intercalar):** documentada en `notas/NOTAS.md` §5 para confirmación de Juan Barreto.
- [ ] **Sadin:** cita `p. 58 [PDF]` — confirmar folio impreso.

## Observaciones del autor (rondas de revisión)
- [x] **2026-11-29 — Entrega de primer borrador (`en_revision`):** Encabezado unificado; marcador de nota `[^3]`; erratas (punto 21, `Lippmann`, `Durkheim`, `Gomis`, `Fowler`); adenda espejo «Manual mínimo para habitar pantallas, redes y algoritmos» (tesis 41–52, notas `[^olmedo]` y `[^sadin]`). Validación `0` errores, PDF `dist/cap_20_parte4_ensayo_4.pdf` y reporte `dist/cambios_cap_20_parte4_ensayo_4.md`.
- [ ] **En espera de revisión del autor:** aguardar observaciones o aprobación explícita de Juan Barreto sobre `dist/cap_20_parte4_ensayo_4.pdf` antes de la Fase 4.
