---
status: in-progress
owner: JCarrascoF
---

# Isonoma — Spec del Visor Normativo y Gestión de Packs (`pack-settings`)

> **Relación con [`docs/product/functional.md`](../functional.md) y [`docs/product/spec/design-system.md`](design-system.md):**
> define la segunda pestaña unificada (*"Visor normativo"* / *"Legal pack viewer"*) para inspeccionar los packs `.sqlite` cargados, consultar su integridad `SHA-256`, activar o desactivar packs en la PoC y navegar sus artículos y relaciones de grafo de forma clara.

Convenciones: `R#` = requisito, `X#` = no-requisito (out of scope), `T#` = criterio de aceptación verificable.

---

## §1 Requisitos

- **R1 (Pestaña unificada en cabecera de 2 vistas):** `.view-nav` mantiene exactamente 2 pestañas (*"Guía ciudadana"* / *"Citizen guide"* y *"Visor normativo"* / *"Legal pack viewer"*), preservando la estabilidad geométrica de `.masthead` en desktop (`≥ 820px`). (`T1`)
- **R2 (Banda superior de packs `.sqlite` cargados):** la parte superior del *Visor normativo* muestra los packs compilados (`PACKS`) en estilo editorial de cuaderno: área legal, archivo `.sqlite`, número de unidades/aristas, estado de integridad (`SHA-256`), selección para filtrar el visor por pack (o *Todos*) e interruptor para activar/desactivar cada pack en la PoC. (`T1`, `T2`)
- **R3 (Activación y desactivación de packs en la PoC):** cada pack tiene un interruptor en sesión (activos por defecto). Si un pack está desactivado, `routeIntakeText` lo trata como no disponible: las consultas de ese ámbito pasan al estado *"Ámbito aún no cubierto en esta PoC"* (`out_of_scope`). (`T3`, `T4`)
- **R4 (Lista de artículos legible en dos líneas):** cada artículo en la columna izquierda muestra el título a ancho completo en la línea superior y su `citation_key` + pack en una línea secundaria discreta, sin aplastar el texto. (`T1`)
- **R5 (Lector literal estructurado y aristas navegables):** el lector derecho muestra área legal, nivel normativo, enlace oficial y estado `SHA-256` legible, junto a las relaciones del grafo en lenguaje claro (*"Cita a"*, *"Citado por"*, *"Desarrolla"*, *"Interpreta"*) con el título del artículo conectado y navegación a 1 clic. (`T2`)
- **R6 (Bilingüismo `EN | ES` y accesibilidad):** todos los textos, etiquetas e interruptores se traducen al alternar `EN | ES` y son operables por teclado con `:focus-visible`. (`T1`, `T3`)

## §2 Exclusiones (Out of Scope)

- **X1:** En el PoC estático (`docs/index.html`) no se importan archivos `.sqlite` binarios desde disco ni se descargan packs remotos.
- **X2:** No se persisten preferencias en servidor; el estado de packs activos vive en memoria de la sesión del navegador.

## §3 Criterios de aceptación (Tests)

| Test | Requisitos | Verificación |
|---|---|---|
| **T1** (`normative-viewer-and-header-stability`) | R1, R2, R4, R6 | Pulsar *"Visor normativo"* / *"Legal pack viewer"* muestra la banda de los 4 packs, el filtro por pack y la lista legible en dos líneas, sin saltos en `.masthead` al alternar `EN | ES`. |
| **T2** (`pack-filter-and-clickable-edges`) | R2, R5 | Seleccionar un pack filtra la lista de artículos; hacer clic en una arista del lector derecho navega al artículo conectado. |
| **T3** (`toggle-pack-coverage-routing`) | R3, R6 | Desactivar el pack `consumo` y enviar *"Un vendedor de coches me obliga a pagar el cambio de nombre en una gestoría"* en Guía ciudadana enruta a `out_of_scope`; reactivarlo vuelve a enrutar a `car_gestoria_unfair`. |
| **T4** (`toggle-pack-blocks-all-disabled`) | R3 | Si se desactivan todos los packs, cualquier consulta muestra el estado `out_of_scope`. |
