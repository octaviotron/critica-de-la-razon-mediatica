# Mapa Argumental y Conceptual de la Obra (`notas/mapa_obra.md`)

Panorámica condensada de los **33 capítulos base** (más el futuro Prefacio) de ***Crítica de la Razón Mediática*** (Juan Barreto Cipriani).  
**Propósito:** Evitar el «efecto túnel» al editar un capítulo por sesión: permite ver qué tesis, conceptos y autores se trabajan en el resto del libro, evitar repeticiones al incorporar bibliografía nueva y trazar remisiones internas coherentes.

> **Mantenimiento:** Cada vez que se apruebe un capítulo, actualizar su línea de **2.ª edición** y el registro final de autores/conceptos ya introducidos.

> **Clasificación de autoría (`autoria` en `libro.yaml`):** `propia` = voz de Juan Barreto (lote principal de revisión) · `ajena` = texto invitado (🔒) · `aparato` = materia de cierre (bibliografía, glosario, onomástico, anexo `A1`) · `preliminares` = front matter. Detalle en `SSOT/flujo_editorial_segunda_edicion.md` §1.1.

---

## Preliminares, Índice y Agradecimientos (`preliminares`)

* **`00` [`00_preliminares.md`](../libro/00_preliminares.md)** (`254` pal.) — Créditos de la 1.ª ed. (UCV/CIPOST, Caracas, 2006), portadilla y epígrafe general de Deleuze y Guattari. *2.ª ed.:* pendiente.
* **`01` [`01_indice.md`](../libro/01_indice.md)** (`930` pal.) — Índice General. **No editar manualmente**; regenerar con `generar_indice.py --escribir` al cierre. *2.ª ed.:* pendiente.
* **`02` [`02_agradecimientos.md`](../libro/02_agradecimientos.md)** (`544` pal.) — Agradecimientos del autor; cierre político en clave de «cuerpo común del poder constituyente» y «rostro-proceso». *2.ª ed.:* pendiente.

## Pro(Logos) — Primera Edición, 2006 (`prologos_2006`)

* **`03` [`03_liminar.md`](../libro/03_liminar.md)** (`881` pal. · **🔒 Invitado: Michel Maffesoli**) — **Pro(Logos) I:** *La belleza con agudeza y rigor* *(publicado sin foliar como «Liminar» en 2006; integrado como primer prólogo en `libro.yaml` manteniendo su ID de archivo estable)*. Lee la obra desde Weber y la «fuerza impugnadora de lo concreto». *2.ª ed.:* conservar intacto salvo orden expresa.
* **`04` [`04_prologo_1_rigoberto_lanz.md`](../libro/04_prologo_1_rigoberto_lanz.md)** (`1,907` pal. · **🔒 Invitado: Rigoberto Lanz**) — **Pro(Logos) II:** *Comunicación: El clímax de la era posmoderna*. *2.ª ed.:* conservar intacto salvo orden expresa.
* **`05` [`05_prologo_2_nelson_guzman.md`](../libro/05_prologo_2_nelson_guzman.md)** (`1,866` pal. · **🔒 Invitado: Nelson Guzmán**) — **Pro(Logos) III:** *Los nuevos mundos simbólicos*. *2.ª ed.:* conservar intacto salvo orden expresa.
* **`06` [`06_prologo_3_magaldy_tellez.md`](../libro/06_prologo_3_magaldy_tellez.md)** (`2,580` pal. · **🔒 Invitado: Magaldy Téllez**) — **Pro(Logos) IV:** *Trayectos claves para pensar el socialismo como pasión*. *2.ª ed.:* conservar intacto salvo orden expresa.

## Apertura y Preámbulo (`apertura`)

* **`[futuro]` [`prefacio_segunda_edicion.md`](capitulos/prefacio_segunda_edicion.md)** *(solo definido en notas — aún no creado en `libro/`)* — Balance 2006 → actualidad, puente biopolítica/psicopolítica/IA y clave de lectura de la 2.ª edición.
* **`07` [`07_preambulo.md`](../libro/07_preambulo.md)** (`12,784` pal. base → `13,681` pal. en borrador · **Prioritario**) — Gran apertura metodológica y estilística (*Profecías y realidades tecnológicas*, *La era de las conexiones*, *Urgencias de la teoría*, *Cuestión de Método*, *El drama de la escritura*, *Algo sobre nosotros mismos*). *Fuentes mapeadas:* Cortina, Sadin (×2), Harari (*Nexus* + estudios *Homo Deus*), Han (*Infocracia* + *Psicopolítica*), Dennis (contexto), Bostrom, Reyes Matute, UNESCO. *2.ª ed.:* **en revisión** (primer borrador compilado en `dist/cap_07_preambulo.pdf`; introduce a Sadin, Harari, Han y Cortina —*giro conminatorio*, *dataísmo*, *régimen de la información / infocracia*, *promptismo*—; 4 apartados finales preservados íntegros).

## Bloque 1 — Primera Parte: Aproximación a una caja de herramientas

* **`08` [`08_parte1_ensayo_1.md`](../libro/08_parte1_ensayo_1.md)** (`7,084` pal. · **Prioritario**) — *Crisis de la teoría del valor y nuevo dispositivo información-comunicación*. Metabolismo del capital, trabajo inmaterial y dispositivo informacional (Foucault, Marx, Boltanski/Chiapello). *Fuentes mapeadas:* Reyes (*iacc_vf*), Harari (*Nexus*), Sadin (2020), Varoufakis (*Tecnofeudalismo*, fichado). *2.ª ed.:* en revisión.
* **`09` [`09_parte1_ensayo_2.md`](../libro/09_parte1_ensayo_2.md)** (`3,519` pal.) — *Un ejercicio sobre materia oscura y agujeros negros, virus y ADN*. Repertorio metafórico científico-filosófico sobre opacidad, contagio y reproducción mediática (Hawking). *Fuentes mapeadas:* Harari (*Nexus*), Bostrom, Reyes Matute. *2.ª ed.:* en revisión.
* **`10` [`10_parte1_ensayo_3.md`](../libro/10_parte1_ensayo_3.md)** (`17,044` pal., `76` notas) — *Un acercamiento crítico a las tradiciones teóricas en el campo de la comunicación*. Recorrido histórico completo: Frankfurt, industria cultural, performativo, escuela norteamericana, efectos, modelos y aportes latinoamericanos. *Fuentes mapeadas:* Olmedo Neri (CLACSO), Reyes (*iacc_vf*). *Errata clave:* `S. i ek` → `S. Žižek`. *2.ª ed.:* en revisión.

## Bloque 2 — Segunda Parte: Cultura(s), campos y massmediática

* **`11` [`11_parte2_ensayo_1.md`](../libro/11_parte2_ensayo_1.md)** (`5,108` pal.) — *Campos híbridos y lecturas transversales*. Sensibilidades colectivas, gusto como campo de fuerzas y estructura simbólica (Vattimo, Bourdieu). *Fuentes mapeadas:* Olmedo Neri (CLACSO), UNESCO. *Omisiones 2006:* `[^15]`, `[^19]` sin llamada (salto `17`). *2.ª ed.:* en revisión.
* **`12` [`12_parte2_ensayo_2.md`](../libro/12_parte2_ensayo_2.md)** (`4,550` pal.) — *¿Una teoría lingüística del valor?* Interacciones lingüísticas como poder simbólico, poder oblicuo y metafórico (Bourdieu, Rossi-Landi, García-Canclini). *2.ª ed.:* en revisión.
* **`13` [`13_parte2_ensayo_3.md`](../libro/13_parte2_ensayo_3.md)** (`6,078` pal.) — *Una incursión en la estética*. Estéticas contemporáneas, 6 principios rizomáticos y pérdida/desplazamiento del aura benjaminiana (Guattari, Žižek, Marx). *Fuentes mapeadas:* Sadin (*La vie spectrale*). *Errata clave:* `S. i ek` → `S. Žižek`. *2.ª ed.:* en revisión.

## Bloque 3 — Tercera Parte: Una visión del significante-signo y del lenguaje

* **`14` [`14_parte3_ensayo_1.md`](../libro/14_parte3_ensayo_1.md)** (`7,864` pal.) — *Caminos de la semiótica*. Par `significante-signo` como pliegue, construcción simbólica, lenguaje-hegemonía y sentido performativo (Ludovico Silva, Kristeva, Deleuze/Guattari). *Fuentes mapeadas:* UNESCO. *Nota truncada 2006:* `[^6]`. *2.ª ed.:* en revisión.
* **`15` [`15_parte3_ensayo_2.md`](../libro/15_parte3_ensayo_2.md)** (`6,154` pal.) — *Los fantasmas del sentido: en el giro hermenéutico de la semiótica*. Hermenéutica, deconstrucción, Hermes y la opacidad del sentido (Deleuze, Nietzsche). *Fuentes mapeadas:* Reyes Matute (opacidad algorítmica). *2.ª ed.:* en revisión.
* **`16` [`16_parte3_ensayo_3.md`](../libro/16_parte3_ensayo_3.md)** (`5,003` pal.) — *El mito: pasaje narrativo del significante-signo al símbolo*. Simbolización, interpretación, el mito como agenciamiento y el sentido fuera del sentido. *2.ª ed.:* en revisión.

## Bloque 4 — Cuarta Parte: Subjetividad, dispositivos y mass-media

* **`17` [`17_parte4_ensayo_1.md`](../libro/17_parte4_ensayo_1.md)** (`7,605` pal.) — *Massmediática y construcción de subjetividad*. Heterogénesis descentrada del sujeto y massmediática como lógica de sentido (Guattari, Virilio, Bourdieu). *Fuentes mapeadas:* Cortina, Sadin (×2), Harari (*Nexus*), Bostrom. *Omisión 2006:* `[^28]` sin llamada; asterisco impar en L19. *2.ª ed.:* en revisión.
* **`18` [`18_parte4_ensayo_2.md`](../libro/18_parte4_ensayo_2.md)** (`6,175` pal.) — *La subjetividad massmediática*. Marcas de los signos mediáticos, operadores y cierre con Žižek sobre el ciberespacio como «gran Otro». *Fuentes mapeadas:* Sadin (×2), Harari (*Nexus*). *2.ª ed.:* en revisión.
* **`19` [`19_parte4_ensayo_3.md`](../libro/19_parte4_ensayo_3.md)** (`9,868` pal. · **Prioritario**) — *TV: ¿Dispositivo o aparato?* Collage de lo social, forma y sagrado, superabundancia del signo mediático (cifras de 2006: «600.000 horas», «500 canales»). *Fuentes mapeadas:* Olmedo Neri (CLACSO), Sadin (×2), Abuchaibe (BBC/Palantir). *2.ª ed.:* en revisión.
* **`20` [`20_parte4_ensayo_4.md`](../libro/20_parte4_ensayo_4.md)** (`1,080` pal. · **Piloto ideal / Prioritario**) — *Entonces lo mediático: Manual para ver TV*. 40 puntos numerados desde la ritualización cotidiana y el «supermercado de autoservicio» (punto 16) hasta la asimetría estructural y la subjetividad múltiple (punto 40). *Omisión 2006:* `[^3]` sin definición. *2.ª ed.:* en revisión.

## Bloque 5 — Quinta Parte: De la opinión pública a las democracias mass-mediáticas

* **`21` [`21_parte5_ensayo_1.md`](../libro/21_parte5_ensayo_1.md)** (`7,127` pal. · **Prioritario**) — *La mediática en la hegemonía de la producción inmaterial*. Opinión pública como régimen, *Aún Marx* y sobredeterminación mediática de la producción inmaterial. *Fuentes mapeadas:* Olmedo Neri (CLACSO), Reyes (*iacc_vf*), Harari (*Nexus*), Abuchaibe (BBC/Palantir). *2.ª ed.:* en revisión.
* **`22` [`22_parte5_ensayo_2.md`](../libro/22_parte5_ensayo_2.md)** (`5,633` pal. · **Prioritario**) — *La sociedad mediática*. Predominio del significante, «sobreactualidad» y colonización de la democracia (Baudrillard, Touraine). *Fuentes mapeadas:* Cortina, Harari (*Nexus*), Sadin (2020), Orovitz Sanmartino (Jacobin), UNESCO. *2.ª ed.:* en revisión.
* **`23` [`23_parte5_ensayo_3.md`](../libro/23_parte5_ensayo_3.md)** (`9,359` pal. base → `10,564` pal. en borrador · **Prioritario**) — *La massmediatización de la política: su devenir hoy*. Banalización de la política como tecnología del biopoder, desintegración, legitimación y desplazamiento del aura. *Fuentes mapeadas:* Fisher (*Realismo capitalista*), Olmedo Neri (CLACSO), Orovitz Sanmartino (Jacobin), Han (*Infocracia*), Varoufakis (*Tecnofeudalismo*), Cortina, Minotti comp. (*Geopolítica híbrida*), Abuchaibe (BBC/Palantir). *2.ª ed.:* **en revisión** (primer borrador compilado en `dist/cap_23_parte5_ensayo_3.pdf`; debutan M. Fisher y R. A. Olmedo Neri —*realismo capitalista*, *interpasividad*, *hedonía depresiva*, *plataformización*—, dialoga con J. Orovitz Sanmartino, retoma a Han y Varoufakis, e integra el caso electoral de Jordi Wild / *The Wild Project* en *El aura no desaparece, se desplaza*).
* **`24` [`24_parte5_ensayo_4.md`](../libro/24_parte5_ensayo_4.md)** (`4,714` pal. · **Prioritario**) — *La mediática en su ocurrencia política*. Dispositivo de captura y líneas de fuga a la máquina total del sentido hegemónico. *Fuentes mapeadas:* Minotti comp. (*Geopolítica híbrida*), Abuchaibe (BBC/Palantir), Sadin (2020), Orovitz Sanmartino (Jacobin). *Omisiones 2006:* `[^4]` sin definición, `[^2]` sin llamada. *2.ª ed.:* en revisión.

## Bloque 6 — Sexta Parte: La apuesta por la distopía de las multitudes

* **`25` [`25_parte6_ensayo_1.md`](../libro/25_parte6_ensayo_1.md)** (`6,542` pal.) — *Subjetividad y política: del consenso a la voluntad política de la multitud*. Otra idea de Estado y aporía del proceso constituyente. *Fuentes mapeadas:* Orovitz Sanmartino (Jacobin). *2.ª ed.:* en revisión.
* **`26` [`26_parte6_ensayo_2.md`](../libro/26_parte6_ensayo_2.md)** (`9,757` pal.) — *De la revuelta a la reinvención del pueblo*. *Adiós a la sociedad civil*, resistencia y poder constituyente del pueblo (Rancière, Comuna de París). *Fuentes mapeadas:* Minotti comp. (*Geopolítica híbrida*). *2.ª ed.:* en revisión.
* **`27` [`27_parte6_ensayo_3.md`](../libro/27_parte6_ensayo_3.md)** (`9,779` pal.) — *El final de la mosca: la tela arácnida al hilo del cuerpo-potencia*. Culminación filosófica del libro: cuerpo-potencia y «palabra-cuerpo» (Spinoza, Negri, Derrida). *Fuentes mapeadas:* Sadin (*La vie spectrale*). *Omisión 2006:* `[^3]` sin llamada. *2.ª ed.:* en revisión.

## Bloque 7 — Epílogo, Post-scriptum y Aparato Crítico

* **`28` [`28_epilogo.md`](../libro/28_epilogo.md)** (`6,742` pal.) — *Epílogo: ¿Se pueden cartografiar los mass-media?* *Tejiendo ciertas inquietudes* y *Alfabeto de signos incompletos* (`A`–`Z`). *Fuentes mapeadas:* Sadin (*La vie spectrale*). *2.ª ed.:* en revisión.
* **`29` [`29_post_scriptum.md`](../libro/29_post_scriptum.md)** (`9,250` pal. · **🔒 Parcialmente protegido desde L101**) — *Post-scriptum: Por el socialismo*. **Editable (Juan Barreto):** líneas `1–100` (*Primer* y *Segundo movimiento*). **Protegido (Javier Biardeau):** desde la **línea `101`** (`### Tercer movimiento: Entre dinosaurios y unicornios`). *Fuentes mapeadas:* Reyes (*iacc_vf*). *2.ª ed.:* en revisión.
* **`30` [`30_bibliografia.md`](../libro/30_bibliografia.md)** (`4,481` pal.) — Bibliografía general. Consolidar al cierre desde `notas/fuentes/catalogo.yaml` y `notas/NOTAS.md`. *2.ª ed.:* pendiente.
* **`31` [`31_glosario.md`](../libro/31_glosario.md)** (`13,690` pal.) — Glosario (*La caja de herramientas conceptual*, `93` términos base de 2006). Ampliar al cierre con los términos nuevos acordados. *2.ª ed.:* pendiente.
* **`32` [`32_indice_onomastico.md`](../libro/32_indice_onomastico.md)** (`1,738` pal.) — Índice Onomástico. Actualizar **solo al cierre editorial** con la paginación definitiva. *2.ª ed.:* pendiente.
* **`A1` [`anexo_cambios_segunda_edicion.md`](../libro/anexo_cambios_segunda_edicion.md)** *(nuevo anexo de cierre)* — *Anexo editorial: Relación de cambios respecto a la Primera Edición (2006)*. Se alimenta progresivamente desde [`notas/registro_cambios_edicion.md`](registro_cambios_edicion.md) con cada cambio estructural y capítulo aprobado. *2.ª ed.:* en revisión continua (incluye `[E-01]` y `[E-02]`).

---

## Tabla «quién hace qué» (diferenciación y anti-reintroducción)

*Herramienta de edición para evitar reintroducir tesis o conceptos ya aportados por un ensayo vecino. Se actualiza junto con el «Registro Vivo» al aprobar cada capítulo.*

### Quinta Parte — «De la opinión pública a las democracias mass-mediáticas» (21–24)

Los cuatro ensayos comparten el objeto *opinión pública / política mediática*; cada uno aporta una tesis distinta:

| Ensayo | Tesis específica (aporte único) | Concepto-eje |
| :--- | :--- | :--- |
| `21` · *La mediática en la hegemonía de la producción inmaterial* | La opinión pública como **régimen de enunciación** y la **sobredeterminación mediática de la producción inmaterial** («Aún Marx»). | producción inmaterial, opinión pública como régimen |
| `22` · *La sociedad mediática* | El **predominio del significante** y la **«sobreactualidad»**; colonización de la democracia por la lógica del signo. | significante, sobreactualidad |
| `23` · *La massmediatización de la política* | La **banalización de la política como tecnología del biopoder**, sus **problemas de legitimación** y el **desplazamiento del aura** (no desaparece). | banalización, biopoder, legitimación, aura |
| `24` · *La mediática en su ocurrencia política* | El **dispositivo de captura** de lo político y las **líneas de fuga** frente a la máquina total del sentido hegemónico. | captura, líneas de fuga |

### Primera Parte — solapamiento `08` / `09`

| Ensayo | Enfoque | No re-introducir |
| :--- | :--- | :--- |
| `08` · *Crisis de la teoría del valor…* | **Económico-marxista**: crisis del valor-trabajo, trabajo inmaterial y **nuevo dispositivo información-comunicación**. | *(introduce el «dispositivo información-comunicación»)* |
| `09` · *…materia oscura y agujeros negros, virus y ADN* | **Metafórico-científico**: modela opacidad, contagio y reproducción del *mismo* dispositivo por analogía astrofísica y bioquímica. | No re-presentar el «dispositivo información-comunicación» (ya en `08`); `09` es su **ejercicio analógico**. |

---

## Registro Vivo de Autores y Conceptos ya Introducidos en la 2.ª Edición

*(Actualizar al aprobar cada capítulo para evitar re-explicar un mismo autor o concepto como si fuera nuevo en capítulos posteriores.)*

| Autor / Concepto nuevo (2.ª ed.) | Primer capítulo donde se introduce | Capítulos donde se retoma |
| :--- | :--- | :--- |
| **Éric Sadin** (*La inteligencia artificial o el desafío del siglo* + *La vie spectrale*) | `07` | `12`, `13`, `18`, `20`, `24`, `27`, `28` |
| **Y. N. Harari** (*Nexus* / *Homo Deus* / *21 lecciones*) | `07` | `08`, `09`, `16`, `17`, `21`, `22` |
| **B.-C. Han** (*Infocracia* / *Psicopolítica*) | `07` | `10`, `17`, `22`, `23`, `25` |
| **Adela Cortina** (*¿Ética o ideología de la IA?*) | `07` | `22` |
| **Cristóbal Reyes** (*Inteligencia artificial y acumulación de capital*) | `08` | `10`, `21`, `29` |
| **Yanis Varoufakis** (*Tecnofeudalismo*) | `08` | `10`, `12`, `19`, `21`, `23`, `29` |
| **Nick Bostrom** (*Superinteligencia*) | `09` | — |
| **R. A. Olmedo Neri** (*La plataformización…*, CLACSO) | `10` | `11`, `19`, `20`, `21`, `23` |
| **UNESCO** (*Guía para el uso de IA generativa*) | `11` | `14`, `22` |
| **Mark Fisher** (*Realismo capitalista*) | `13` | `15`, `23`, `25`, `26` |
| **J. Orovitz Sanmartino** (*Tecnología digital…*, Jacobin) | `23` | `25` |
| **R. Abuchaibe** (*Palantir*, BBC) | `24` | — |
| **H. Minotti** (comp., *Geopolítica híbrida*) | `24` | `26` |
| *«dataísmo»* (Harari) | `07` | `16`, `22` |
| *«infocracia» / «régimen de la información»* (Han) | `07` | `10`, `22`, `23`, `25` |
| *«psicopolítica»* (Han) | `07` | `17`, `22` |
| *«giro conminatorio»* (Sadin) | `07` | — |
| *«realismo capitalista»* (Fisher) | `13` | `23`, `25` |
| *«plataformización»* (Olmedo Neri) | `10` | `11`, `19`, `20`, `21`, `23` |
| *«tecnofeudalismo» / «capital-nube»* (Varoufakis) | `08` | `10`, `12`, `21`, `23`, `29` |
| *«promptismo»* (Sadin) | `12` | — |

> *Registro verificado contra las citas reales de `libro/` (2026-12-06). Nota: las «Fuentes mapeadas» por capítulo (más arriba) conservan el mapeo previsto; este registro refleja las citas efectivamente incorporadas.*
