# Notas — `11_parte2_ensayo_1.md`

**Capítulo:** `11` — Ensayo I: Campos híbridos y lecturas transversales  
**Sección:** Segunda Parte: Cultura(s), campos y massmediática  
**Archivo editable:** [`libro/11_parte2_ensayo_1.md`](../../libro/11_parte2_ensayo_1.md) | **Extensión base (2006):** 5,108 palabras (folios 177–193)  
**Notas globales:** [`notas/NOTAS.md`](../NOTAS.md)

---

## Enfoque actual del capítulo (base 2006)
Apertura de la Segunda Parte (*Campos híbridos y lecturas transversales*; epígrafes de Vattimo y Bourdieu). Aborda la constitución de las nuevas sensibilidades colectivas, el gusto como campo de fuerzas y la estructura simbólica de la cultura. **Vacío detectado:** el título promete «campos **híbridos**» y «lecturas **transversales**», pero el cuerpo desarrolla casi exclusivamente la teoría *bourdieuiana* de los campos y el gusto; la dimensión de la *hibridación* (García-Canclini, prometida en L57 «iremos abundando más adelante») y la de la *transversalidad* quedan apenas esbozadas.

## Plan de intervención editorial (edición híbrida — aplicado en borrador `en_revision`)

### Fase A — Encabezado, limpieza y omisiones de 2006
1. **Encabezado:** normalizar la parte `# Segunda Parte CULTURA(S), CAMPOS Y MASSMEDIÁTICA` → `# Segunda Parte: Cultura(s), campos y massmediática` (convención ya aplicada en `08`/`21` y en `libro.yaml`), y unificar el título partido `# I CAMPOS HÍBRIDOS` / `## Y LECTURAS TRANSVERSALES` → `# Ensayo I: Campos híbridos y lecturas transversales`.
2. **Comillas angulares simples** (`‹›`, L51): `‹O cambia o no cambia›, ‹Estático o dinámico›` → `"O cambia o no cambia", "Estático o dinámico"` (decisión 6: `""` para énfasis/citas internas).
3. **Nota `[^20]`:** añadir punto final (`p. 222` → `p. 222.`).
4. **Omisiones reales del impreso (restaurar numeración):** marcar las llamadas `cuestión cultural15` → `cuestión cultural[^15]` (L57), `acumulación material17` → `acumulación material[^17]` (L69) y `la moda19` → `la moda[^19]` (L73); **extraer** la cita larga de Negri incrustada en la nota `[^16]` (tras `p. 24. 17`) a una nota `[^17]` propia, restaurando el número `17` que el impreso saltó.

### Fase B — Diálogos de actualización (3, uno liviano)
5. **Gusto algorítmico y atención** (cierre, tras L79): la «distinción» y la *economía de las prácticas* de Bourdieu quedan hoy delegadas a los sistemas de recomendación (Spotify, Netflix, TikTok), que automatizan la «consagración» y segmentan el gusto en micro-nichos; el *extractivismo atencional* captura la sensibilidad (eje `NOTAS.md` §2) y los grandes modelos homogeneizan la diversidad. Con **Olmedo Neri** (plataformización, *retomado* de `10`) y **UNESCO** (diversidad lingüística/cultural, p. 27). Notas `[^olmedo]` y `[^unesco]`.
6. **Campos híbridos y culturas híbridas** (tras L57, donde el capítulo promete abundar sobre García-Canclini): desarrollar la *hibridación* que el título anuncia y el cuerpo deja pendiente — **García-Canclini** (*Culturas híbridas*, ya citado en `[^15]`) + hibridación físico/digital (**Kingsley L. Dennis**, contexto) + ejemplo contemporáneo de hibridación cultural latinoamericana en entornos digitales. Rellena el vacío entre el título «campos híbridos» y el desarrollo solo *bourdieuiano* de los campos.
7. **Lecturas transversales** (liviano, puede plegarse a §6): recuperar la *transversalidad* (Guattari, ya en el vocabulario del libro — nota `[^5]`) que el subtítulo anuncia, conectando los campos con el rizoma/transversalidad de las sensibilidades digitales.

### Fase C — Validación y entrega
8. Auto-revisión de voz (sin los 5 anti-patrones), `validar_libro.py --capitulo 11` → `0` errores (las omisiones `15`/`19` deben desaparecer), PDF limpio + `reporte_cambios.py --incluir-diffs`, `estado: "en_revision"`, resumen de 5–10 viñetas.

## Sugerencias de actualización y ampliación
- [x] Actualizar el análisis de la «dinámica energética del gusto» (Bourdieu) frente a los sistemas de recomendación algorítmica (Spotify, Netflix, TikTok), que automatizan y segmentan el gusto en micro-nichos.
- [x] Conectar los «campos híbridos» con **Kingsley L. Dennis** (hibridación entre lo físico y lo digital en las nuevas sensibilidades colectivas).
- [x] Revisar si conviene añadir ejemplos contemporáneos de hibridación cultural latinoamericana en entornos digitales.

## Erratas y detalles técnicos heredados de 2006
- [x] Separar `[^7]:` (antes pegada al final de `[^6]:`).
- [x] Revisar omisiones reales del impreso de 2006: dos definiciones al pie sin llamada en el cuerpo (y salto del número 17 en la numeración original).
- [x] Unificar el encabezado partido `# I CAMPOS HÍBRIDOS` / `## Y LECTURAS TRANSVERSALES`.
- [x] Revisar comillas angulares simples (`‹›`) en línea 51 y añadir punto final a la nota `[^20]` (L119).
- [x] Grafía de nombre de 2006 (verificado 2026-12-06): `Valery` → `Valéry` (Paul Valéry, L43 ×2).

## Autores, citas o frases adicionales por incluir
- [x] **Olmedo Neri** (plataformización, *retomado* de `10`) y **UNESCO** (diversidad lingüística/cultural) — diálogo del «gusto algorítmico» (notas `[^olmedo]`, `[^unesco]`).
- [x] **Kingsley L. Dennis** (hibridación físico/digital) — contexto, integrado sin cita de página.

## Pendientes de verificación y notas temporales (resolver antes de `estado: aprobado`)
- [ ] **IDs temporales por renumerar al cierre:** `[^olmedo]`, `[^unesco]`.
- [ ] **Nota `[^15]`:** conserva la grafía «García Canclini» (sin guion) en la cita; al cierre evaluar uniformar con «García-Canclini» (usado en el cuerpo).
- [ ] **`Hibridación` como candidato al Glosario** (hoy sin entrada en `31_glosario.md`; el diálogo de §B6 lo introduce).

## Observaciones del autor (rondas de revisión)
- [x] **2026-11-29 — Entrega de primer borrador (`en_revision`):** Aplicado el plan ampliado (encabezado de parte y de ensayo unificados; comillas `‹›` → `""`; punto final `[^20]`; restauración de omisiones `[^15]`/`[^17]`/`[^19]`; diálogos de hibridación/García-Canclini+Dennis y de gusto algorítmico/Olmedo Neri+UNESCO). Validación `0` errores (desaparecen las 2 advertencias de omisión), PDF `dist/cap_11_parte2_ensayo_1.pdf` (14 págs., 5.108 → 5.561 pal., 19 → 22 notas) y reporte `dist/cambios_cap_11_parte2_ensayo_1.md`.
- [ ] **En espera de revisión del autor:** aguardar observaciones o aprobación explícita de Juan Barreto sobre `dist/cap_11_parte2_ensayo_1.pdf` antes de la Fase 4 (cierre editorial del capítulo).
