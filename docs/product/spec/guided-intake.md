---
status: done
owner: JCarrascoF
---

# Isonoma — Spec de Entrada Guiada Ciudadana (`guided-intake`)

> **Relación con [`docs/product/functional.md`](../functional.md) y [`docs/product/spec/design-system.md`](design-system.md):**
> define el contrato de entrada libre sin jerga jurídica y desambiguación posterior para situar a cualquier persona —haya iniciado o no un trámite previo— en el nodo exacto del flujo.

Convenciones: `R#` = requisito, `X#` = no-requisito (out of scope), `T#` = criterio de aceptación verificable.

---

## §1 Requisitos

- **R1 (Punto de entrada único en texto libre):** la vista inicial muestra un campo de texto abierto (*"Cuéntanos brevemente qué te pasa"* / *"Tell us briefly what happened"*) y un botón de acción principal, sin obligar al usuario a elegir entre categorías jurídicas prefabricadas. (`T1`)
- **R2 (Atajos de ejemplo discretos):** debajo del campo libre pueden mostrarse 2–3 ejemplos clicables discretos (incluyendo al menos un caso donde el ciudadano aún no ha presentado escrito) para pruebas rápidas sin escribir. (`T1`)
- **R3 (Desambiguación posterior, no previa):** las preguntas de desambiguación (*¿ya presentaste escrito?*, *¿recibiste respuesta?*, *¿afecta a dominio público?*, *¿es órgano principal?*) se muestran **después** de que el usuario envíe su texto o elija un ejemplo, nunca antes. (`T2`)
- **R4 (Soporte de estado previo "aún no presentado"):** si `has_filed === false`, la máquina de estados no asume un procedimiento en curso; dirige al estado `not_filed_yet` con instrucciones concretas para presentar y registrar la solicitud oficial y activar el cómputo de plazos. (`T3`)
- **R5 (Traductor de intención determinista en PoC estático):** en `docs/index.html`, la extracción inicial de hechos desde el texto libre se realiza mediante un clasificador léxico local en el navegador (bilingüe `EN | ES`). (`T2`)

## §2 Exclusiones (Out of Scope)

- **X1:** En el PoC estático de GitHub Pages (`docs/index.html`) no se invoca ningún LLM remoto ni backend; la integración con LLM local/MCP pertenece a Q3.
- **X2:** No se almacenan ni envían textos introducidos por el usuario fuera del navegador.

## §3 Criterios de aceptación (Tests)

| Test | Requisitos | Verificación |
|---|---|---|
| **T1** (`free-text-initial-state`) | R1, R2 | Al cargar `docs/index.html`, se muestra el campo de texto libre y los chips discretos de ejemplo, sin veredicto ni preguntas de desambiguación visibles todavía. |
| **T2** (`intent-routing-and-clarify`) | R3, R5 | Escribir *"el ayuntamiento no me contesta"* (o pulsar un ejemplo) revela las preguntas de desambiguación con los valores iniciales inferidos y el veredicto correspondiente. |
| **T3** (`not-filed-yet-state`) | R4 | En `evaluate_workflow.py` (`gc_not_filed_yet`) y en `docs/index.html`, marcar que aún no se ha presentado escrito sitúa al usuario en `not_filed_yet` (Paso 0: registro oficial). |
