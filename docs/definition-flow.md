# Flujo de definición, especificación e implementación

## Propósito

Convertir entradas libres —ideas, conceptos, observaciones o instrucciones— en un contrato funcional y técnico completo, aprobado y comprobable; después implementar únicamente ese contrato.

## Principios

- **La documentación de trabajo describe el estado vigente.** No conservar snapshots, changelogs, decisiones supersedidas ni registros de cierres en los documentos canónicos. Git conserva las versiones anteriores.
- **La entrada del usuario no es todavía una spec.** No asumir que cada frase prescribe una solución ni completar ambigüedades silenciosamente.
- **Una capacidad tiene una definición vigente.** Si cambia, actualizar su documentación y spec existentes. Crear una spec solo para una capacidad nueva, no para un ticket, corrección o tanda temporal de trabajo.
- **Fuentes de verdad:** `functional.md` define decisiones de producto y comportamiento de alto nivel; `technical.md` define arquitectura y contratos técnicos; la spec define el contrato de aceptación completo y comprobable de la capacidad. Evitar copias divergentes: referenciar la spec para el detalle.
- **Definir e implementar son autorizaciones distintas.** La aprobación de una spec no autoriza a escribir código.

## Etapas

### 0. Recibir la entrada

Tratar la entrada libre o una idea de [`ideas.md`](ideas.md) como material de entrada, no como documentación canónica. No crear todavía una spec ni cambiar código. Si se acepta pero **no se va a definir ni implementar ahora**, se registra en *Pendiente de especificar* de [`PLAN.md`](PLAN.md).

### 1. Extraer y refinar la intención

Descomponer la entrada en:
- problema u objetivo del usuario;
- comportamiento solicitado;
- propuesta de solución (no asumir que es obligatoria);
- restricción o invariante;
- ejemplo, excepción o pregunta pendiente.

### 2. Resolver decisiones y modelar el comportamiento

Para cada capacidad afectada, concretar actor, flujo principal, flujos alternativos/errores, datos que cambian, accesibilidad, bilingüismo (`EN | ES`), exclusiones y default aceptado. No usar términos subjetivos sin criterio verificable.

### 3. Comprobar el contexto actual

Inspeccionar documentos, código y tests necesarios para localizar la capacidad propietaria y detectar dependencias o contradicciones. Si introduce tokens o patrones UI transversales, ubicarlos en `docs/product/spec/design-system.md`.

### 4. Actualizar las definiciones vigentes

- Comportamiento de producto → `docs/product/functional.md` (o `docs/<modulo>/functional.md`).
- Arquitectura o contrato técnico → `docs/product/technical.md` (o `docs/<modulo>/technical.md`).

### 5. Escribir o actualizar la spec de capacidad

Ubicación: `docs/product/spec/<capacidad>.md` (o `docs/<modulo>/spec/<capacidad>.md`), en `kebab-case`.

Formato requerido:
- Frontmatter con `status: draft | defined | in-progress | done` y `owner`.
- `R#` — comportamiento o invariante que debe cumplirse.
- `X#` — comportamiento explícitamente fuera de alcance o no soportado.
- `T#` — criterio de aceptación verificable (numeración local a la spec; cada `R#` observable cita al menos un `T#`).

### 6. Puerta de preparación y aprobación

Presentar síntesis de alcance, decisiones, exclusiones y cobertura de requisitos. Solo tras aprobación explícita del usuario, pasar el frontmatter a `status: defined` y añadir la spec a `docs/PLAN.md`.

### 7. Autorizar y planificar la implementación

Con petición explícita posterior a la definición:
1. confirmar `status: defined`;
2. crear rama dedicada (`feat/<scope>`, `fix/<scope>`, `docs/<scope>`);
3. crear `PLAN.md` raíz temporal con unidades concretas;
4. cambiar la spec a `status: in-progress` e implementar los `R#` sin violar los `X#`.

### 8. Verificar y cerrar

Ejecutar los tests y scripts acordados. Comprobar que código, tests y documentos describen el mismo comportamiento vigente. Cambiar la spec a `status: done`, quitarla de *Specs activas* en `docs/PLAN.md` y retirar el `PLAN.md` raíz.

## Estados de una spec

- `draft` — en refinamiento; no implementable.
- `defined` — aprobada, completa y lista para implementar.
- `in-progress` — implementación autorizada y en curso.
- `done` — implementada y verificada; el contrato vigente queda como referencia.
