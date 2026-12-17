---
status: in-progress
owner: JCarrascoF
---

# Isonoma — Spec de Entrada Guiada Ciudadana (`guided-intake`)

> **Relación con [`docs/product/functional.md`](../functional.md) y [`docs/product/spec/design-system.md`](design-system.md):**
> define el contrato de entrada libre sin jerga jurídica, enrutamiento multi-ámbito sobre packs `.sqlite` separados y desambiguación posterior para situar a cualquier persona en el nodo exacto del flujo.

Convenciones: `R#` = requisito, `X#` = no-requisito (out of scope), `T#` = criterio de aceptación verificable.

---

## §1 Requisitos

- **R1 (Punto de entrada único en texto libre):** la vista inicial muestra un campo de texto abierto (*"Cuéntanos brevemente qué te pasa"* / *"Tell us briefly what happened"*) y un botón de acción principal, sin obligar al usuario a elegir entre categorías jurídicas prefabricadas. (`T1`)
- **R2 (Atajos de ejemplo multi-ámbito discretos):** debajo del campo libre se muestran ejemplos clicables discretos en lenguaje cotidiano que cubren los 4 packs legales de la PoC: trámite municipal sin respuesta / aún no presentado (`procedimiento-administrativo`), ruido vecinal (`propiedad-horizontal-y-ordenanzas`), garantía de teléfono móvil a los 3 meses y pago de gestoría impuesto por vendedor de coche (`consumo`), y cobro de honorarios de inmobiliaria al inquilino (`arrendamientos-urbanos`). (`T1`, `T2`)
- **R3 (Enrutamiento determinista desde lenguaje cotidiano hacia packs `.sqlite` por área legal):** el sistema compila packs `.sqlite` independientes organizados por área legal / cuerpo normativo (`procedimiento-administrativo`, `propiedad-horizontal-y-ordenanzas`, `consumo`, `arrendamientos-urbanos`), cada uno con sus fuentes oficiales curadas y su(s) workflow(s) declarativo(s). En `docs/index.html`, un clasificador léxico bilingüe (`EN | ES`) traduce el relato cotidiano al pack legal y flujo candidato sin exponer categorías jurídicas en la entrada. (`T2`, `T6`)
- **R4 (Desambiguación posterior dependiente del ámbito):** las preguntas de desambiguación (p. ej. *¿ya presentaste escrito?* en procedimiento administrativo; *¿es vecino de vivienda o local comercial?* en ruido; *¿compraste a empresa o a particular?* en consumo; *¿es vivienda habitual o temporada?* en arrendamientos) se muestran **después** de enviar el texto o elegir ejemplo, nunca antes. (`T2`, `T3`)
- **R5 (Soporte de estado previo "aún no presentado" en vía administrativa):** cuando el pack es `procedimiento-administrativo` y `has_filed === false`, la máquina de estados dirige al estado `not_filed_yet` con instrucciones concretas para presentar y registrar la solicitud oficial y activar el cómputo de plazos. (`T3`)
- **R6 (Respuesta honesta fuera de cobertura):** si el texto libre no encaja con suficiente señal en ninguno de los packs cargados, la PoC no fuerza un diagnóstico falso: muestra un estado explícito de *"Ámbito aún no cubierto en esta PoC"* / *"Topic not yet covered in this PoC"*, lista los ámbitos disponibles y ofrece descargar el relato anonimizado (`.md`) para llevarlo a otra herramienta o profesional. (`T7`)
- **R7 (Aviso explícito de alcance en el dossier exportado):** el *Clean Case Bundle* (`.md`) descargable incluye el aviso claro indicando que Isonoma facilita la investigación normativa y orientación procedimental sobre fuentes oficiales, sin constituir consejo jurídico vinculante ni sustituir la opción de acudir a un profesional, manteniendo la vista principal ciudadana limpia y sin ruido visual. (`T5`)
- **R8 (Vista previa opcional de prueba documental anonimizada en local):** el usuario puede cargar en 1 clic un ejemplo realista o pegar texto de un documento del caso y previsualizar en vivo en el navegador su conversión a Markdown limpio para IA con marcadores PII deterministas (`[PERSON_1]`, `[ID_DOC_1]`, `[ADDRESS_1]`, `[CASE_REF_1]`, `[EMAIL_1]`, `[PHONE_1]`), etiquetado honestamente como vista previa PoC en navegador del pipeline `antiquarIO`. (`T4`)
- **R9 (Exportación de *Clean Case Bundle* `.md`):** la tarjeta de resultado incluye una acción funcional para descargar un archivo `.md` autocontenido con el relato y la prueba 100 % anonimizados (cero PII), los artículos literales multi-nivel aplicables del pack activo con sus hashes `SHA-256` y aristas, el itinerario procedimental, los plazos y un prompt anclado para usar en cualquier IA externa o local. (`T5`)

## §2 Exclusiones (Out of Scope)

- **X1:** En el PoC estático de GitHub Pages (`docs/index.html`) no se invoca ningún LLM remoto ni backend; la integración con LLM local/MCP pertenece a Q3.
- **X2:** No se almacenan ni envían textos o documentos introducidos por el usuario fuera del navegador.
- **X3:** La PoC no pretende cubrir todo el ordenamiento jurídico; solo modela los 4 packs curados (`procedimiento-administrativo`, `propiedad-horizontal-y-ordenanzas`, `consumo`, `arrendamientos-urbanos`).

## §3 Criterios de aceptación (Tests)

| Test | Requisitos | Verificación |
|---|---|---|
| **T1** (`free-text-initial-state`) | R1, R2 | Al cargar `docs/index.html`, se muestra el campo de texto libre y los chips discretos de los escenarios multi-ámbito, con el panel opcional de documento plegado y sin veredicto, nota de alcance ni preguntas de desambiguación visibles todavía. |
| **T2** (`multi-domain-intent-routing`) | R2, R3, R4 | Enviar cualquiera de los 5 relatos cotidianos (ayuntamiento no contesta, vecino hace ruido, móvil con defecto a los 3 meses, vendedor de coche impone gestoría, inmobiliaria cobra cuota de alquiler) selecciona el pack y flujo correcto y revela sus preguntas de desambiguación con los valores inferidos. |
| **T3** (`not-filed-yet-state`) | R4, R5 | En `evaluate_workflow.py` (`gc_not_filed_yet`) y en `docs/index.html`, marcar `has_filed === false` en el pack `procedimiento-administrativo` sitúa al usuario en `not_filed_yet` (Paso 0: registro oficial). |
| **T4** (`local-evidence-redaction-preview`) | R8 | En `docs/index.html`, cargar el ejemplo documental o pegar texto lo convierte a Markdown estructurado y sustituye nombre, DNI, domicilio, expediente, email y teléfono por `[PERSON_1]`, `[ID_DOC_1]`, `[ADDRESS_1]`, `[CASE_REF_*]`, `[EMAIL_1]` y `[PHONE_1]`. |
| **T5** (`clean-case-bundle-export`) | R7, R9 | En la tarjeta de veredicto, descargar el dossier `.md` genera un fichero con cero PII, aviso de alcance, artículos literales vigentes con `SHA-256`, plazos y prompt anclado del pack activo. |
| **T6** (`separate-packs-build-and-golden-cases`) | R3 | `poc/build_sample_pack.py` y `poc/evaluate_workflow.py` compilan los 4 packs `.sqlite` separados y ejecutan con éxito todos los `golden_cases` de cada ámbito (incluido el caso de reforma LAU 12/2023 en `arrendamientos-urbanos`). |
| **T7** (`out-of-scope-honest-fallback`) | R6 | Introducir un texto fuera de los 4 ámbitos (p. ej. *"quiero reclamar una multa de aparcamiento"* o *"tengo una duda sobre el IRPF"*) muestra el estado explícito de ámbito no cubierto, los ámbitos disponibles y la opción de descarga anonimizada, sin emitir veredicto jurídico falso. |
