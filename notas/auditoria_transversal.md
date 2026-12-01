# Auditoría Transversal del Libro en Revisión (`notas/auditoria_transversal.md`)

Análisis del contenido de los capítulos **en revisión** (`en_revision`: `07`–`29` + `A1`, 24 capítulos) para hallar correcciones puntuales y de coherencia entre capítulos, sin recargar el libro completo en contexto (Política de Lectura Progresiva, `AGENTS.md` §4).

## Alcance y regla de aplicación

- **Detección:** barrido sobre los **34** archivos de `libro/` (la uniformidad salta a capítulos fuera de revisión).
- **Aplicación:** solo los **24 en revisión**; los hallazgos en `pendiente` (`01`, `30`, `32`…) se **anotan y difieren al cierre**.
- **Salida:** este documento (nunca `libro/` directamente).
- **Regla de oro:** lo marcado «requiere autor» solo se **lista**, no se corrige.

---

## 1. Matriz de dimensiones (validada por el autor el 2026-12-01)

### Bloque A — Uniformidad gráfica y tipográfica *(automatizable, sin autor)*

| # | Dimensión | Qué detectar | Método |
|:-:|:---|:---|:---|
| A1 | `Masmediática` | ocurrencias con una `s` | `buscar_libro.py` |
| A2 | `García Canclini` | grafía sin guion | `buscar_libro.py` |
| A3 | Comillas | `‹›` angulares simples; `«»` vs `""` | grep `‹` / `›` |
| A4 | Notas al pie | sin `Ibíd.`/`Op. cit.`/punto final | revisión de fichas |
| A5 | Encabezados partidos | títulos en 2–3 líneas y `## -`/`### -` | `validar_libro.py` + greps |

### Bloque B — Nombres propios y erratas de autor *(mixto)*

| # | Dimensión | Objetivo | ¿Autor? |
|:-:|:---|:---|:---:|
| B1 | `Lippman`→`Lippmann` | cap. `10`, `20` | No |
| B2 | `Gumis`→`Gomis`, `Foweler`→`Fowler` | cap. `20`, `30`, `32` | No |
| B3 | `S. i ek`→`S. Žižek` | cap. `10`, `13` | No |
| B4 | `Gurvitch`/`Murdok`/`Félix Paul Lazarsfeld` | cap. `10` | **Sí** |
| B5 | `Valery`/`teragónico` | cap. `13` | **Sí** |
| B6 | `Meats`/`Lotean` | cap. `14` | **Sí** |
| B7 | Título Lukács | cap. `29` | **Sí** |

### Bloque C — Aparato crítico y notas *(mixto)*

| # | Dimensión | Detalle | ¿Autor? |
|:-:|:---|:---|:---:|
| C1 | 7 omisiones 2006 | `[^3]`(20) · `[^4]`(24) · `[^15]/[^19]`(11) · `[^28]`(17) · `[^2]`(24) · `[^3]`(27) | **Sí** |
| C2 | Nota truncada `[^6]` cap. `14` | lugar/año FCE | **Sí** |
| C3 | IDs temporales `[^sadin]`… | renumerar al cierre | No (cierre) |
| C4 | Folios `[PDF]` | → folio impreso (libros) o mantener (web) | No (cierre) |
| C5 | `[VERIFICAR]` editoriales | Sadin 2023 (Grasset), etc. | No |
| C6 | Fecha Varoufakis cap. `08` | «6 jul 2025» | **Sí** |
| C7 | Página Harari *21 lecciones* cap. `17` | folio | **Sí** |

### Bloque D — Terminología y Glosario *(consolidación al cierre)*

| # | Dimensión | Estado |
|:-:|:---|:---|
| D1 | «Razón mediática» sin ancla conceptual | **requiere autor** |
| D2 | 9 definiciones redactadas | consolidar en `31` al cierre |
| D3 | Términos nuevos (`Dataísmo`, `Capital-nube`, `Psicopolítica`…) | consolidar en `mapa_obra.md` + Glosario |
| D4 | 93 términos base + anti-patrones | cotejar deriva de vocabulario |

### Bloque E — Coherencia argumental *(Capa 2, sin autor)*

| # | Dimensión | Instrumento |
|:-:|:---|:---|
| E1 | Solapamiento `08`/`09` | tabla «quién hace qué» |
| E2 | Parte V (`21`–`24`): tesis únicas | tabla «quién hace qué» |
| E3 | Reintroducciones de conceptos | Registro Vivo |
| E4 | Desbalance de extensión | conteo `07`/`09`/`10` |

### Bloque F — Voz y estilo *(Capa 3, requiere lectura)*

| # | Dimensión | Detalle |
|:-:|:---|:---|
| F1 | Densidad metafórica | `09`, `23`, `27`, `28` |
| F2 | Legibilidad / signposting | párrafos 400–600 palabras |

### Bloque G — Sincronización documental *(sin autor, sin tocar libro/)*

| # | Dimensión | Acción |
|:-:|:---|:---|
| G1 | `mapa_obra.md` desactualizado | sincronizar estado |
| G2 | Registro Vivo vacío | repoblar al aprobar |
| G3 | Fichas espejo (sin-autor vs con-autor) | listado único en `notas/` |

---

## 2. Resultados de la Capa 1 (barrido automatizado, 2026-12-01)

### Bloque A

| # | Resultado | Estado |
|:-:|:---|:---|
| A1 | `Masmediática` (una `s`): **1** en `01_indice.md` L67. `17`/`23`/`28` ya limpios. | Diferido (índice se regenera al cierre) |
| A2 | `García Canclini` (sin guion): **8** → `10` L129 · `11` L113 · `12` L33, L77, L137, L159, L167 · `27` L171 | **Aplicable** (todos en revisión) |
| A3 | Comillas `‹›`: **0** | ✅ limpio |
| A4 | `Ibíd.`/`Op. cit.`/punto final | Pendiente revisión manual de fichas (ya se observa uso correcto de `Op. cit.`) |
| A5 | Encabezados partidos y `## -`/`### -`: **0** | ✅ limpio |

### Bloque B

| # | Resultado | Estado |
|:-:|:---|:---|
| B1 | `Lippman` (sin `n` final): **0** (ya `Lippmann` en `10` L193 y `20` L67) | ✅ limpio |
| B2 | `Gumis`/`Foweler`: **4** → `30` L169 (`FOWELER`), L192 (`GUMIS`) · `32` L73 (`FOWELER`), L92 (`GUMIS`). Cap. `20` ya limpio. | Diferido (aparato `30`/`32`) |
| B3 | `S. i ek`: **0** | ✅ limpio |

### Bloque C

| # | Resultado | Estado |
|:-:|:---|:---|
| C5 | `[VERIFICAR` en `libro/`: **0** | ✅ limpio |
| C3 | IDs temporales: **116** ocurrencias (57 con prefijo de letra —`[^sadin]`, `[^fisher]`, `[^han]`, `[^harari]`, `[^varoufakis]`, `[^reyes]`, `[^olmedo]`, `[^unesco]`, `[^zizek]`, `[^bostrom]`, `[^lafferriere]`, `[^dataismo]`, `[^minotti]`, `[^orovitz]`— y 59 con número+letra —`[^1b]`, `[^5b]`, `[^10b]`, `[^27c]`…—) | Diferido (renumerar al cierre) |

---

## 3. Hallazgos nuevos detectados en el barrido (fuera de la matriz)

### [N-01] Ciudad de Han (*Infocracia*) inconsistente entre capítulos

La editorial verificada en `notas/fuentes/catalogo.yaml` es **Taurus, Madrid, 2022**, pero el libro la cita de tres formas distintas:

| Capítulo | Nota | Ciudad citada | Veredicto |
|:---|:---|:---|:---|
| `10` | `[^han]` L513 | Taurus, **Madrid**, 2022 | ✅ |
| `25` | `[^han]` L177 | Taurus, **Madrid**, 2022 | ✅ |
| `22` | `[^7b]` L147 | Taurus, **Barcelona**, 2022 | ❌ → Madrid |
| `23` | `[^1b]` L207 | Taurus, **Barcelona**, 2022 | ❌ → Madrid |
| `07` | `[^20b]` L417 | *Infocracia…*, 2022 (sin editorial ni ciudad) | ❌ → añadir «Taurus, Madrid» |

**Acción:** uniformar a «Taurus, Madrid, 2022» en `22`, `23` y `07` (sin autor; hecho editorial).

---

## 4. Sincronización documental aplicada (G1)

- ✅ `notas/mapa_obra.md`: capítulos `08`–`22` y `24`–`29` actualizados de «2.ª ed.: pendiente» → «2.ª ed.: en revisión» (21 líneas). El mapa queda consistente con `libro.yaml` (24 `en_revision`, 6 `pendiente` de preliminares/aparato).
- ⏳ G2 (Registro Vivo) y G3 (listado fichas sin-autor/con-autor): diferidos.

---

## 5. Estado de la Capa 1 (cerrada)

- ✅ **Capa 1 aplicada** (2026-12-01): A2 (`García-Canclini`, 8) y N-01 (ciudad Han, 3) corregidos en `libro/` (caps. `07`, `10`–`12`, `22`, `23`, `27`).
- ⏳ Diferidos al cierre: A1 (`Masmediática` en `01`), B2 (`Gumis`/`Foweler` en `30`/`32`) y C3 (IDs temporales de notas).
- ✅ Registrado en la bitácora `notas/registro_cambios_edicion.md` §4 como `[A-02]`–`[A-04]`.

## 6. Fase 2 — Pendientes de las Capas 2–3 (próxima sesión)

### Bloque E — Coherencia argumental *(instrumento: `notas/mapa_obra.md` + lectura dirigida)*

- [ ] **E1 · Solapamiento `08`/`09`** — verificar que `09` no re-presente el «dispositivo información-comunicación» ya definido en `08` (tabla «quién hace qué» ya disponible; aplicarla al re-verificar).
- [ ] **E2 · Parte V (`21`–`24`)** — confirmar que cada ensayo sostiene su tesis única sin reintroducir las de sus vecinos (tabla «quién hace qué»).
- [ ] **E3 · Reintroducciones de autores/conceptos** — repoblar el **Registro Vivo** de `notas/mapa_obra.md` (hoy vacío) con los autores/conceptos ya introducidos y sus capítulos de retoma (p. ej. Sadin, Han, Harari, Fisher, Varoufakis, Olmedo Neri, «dataísmo», «infocracia»).
- [ ] **E4 · Desbalance de extensión** — evaluar `07` (~12.800 pal.) frente a `09` (~3.500) y `10` (~17.000); decidir si seccionar/podar `07`.

### Bloque F — Voz y estilo *(instrumento: `SSOT/perfil_voz_autor.md` + lectura dirigida)*

- [ ] **F1 · Densidad metafórica** — `09` y `23` ya podados (Bloque B previo); re-auditar `27` y `28` (evaluados sin cambios por densidad intencional) y confirmar que cada metáfora «hace trabajo analítico».
- [ ] **F2 · Legibilidad / signposting** — localizar párrafos de 400–600 palabras y añadir transiciones y enunciados de tesis en los giros.

> **Modo de ejecución:** cruzar `mapa_obra.md` + lecturas dirigidas con `buscar_libro.py --capitulo <id>` (sin recargar el libro completo). Los hallazgos se anotan aquí y, de aplicar sobre `libro/`, se registran en `notas/registro_cambios_edicion.md`.
