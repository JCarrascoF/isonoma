# Isonoma

Infraestructura pública digital abierta, agnóstica del modelo y *self-hosted* para convertir normativa multi-nivel y procedimientos administrativos en **Open Legal Graph Packs (`.sqlite`)** verificables y sensibles a reformas.

## Convención de branching y commits

- `main` solo se mueve vía merge de ramas. No se hace push directo a `main`.
- Una spec `in-progress` = una rama (`feat/<scope>` o `feat/<scope>-<slug>`, p. ej. `feat/seed-poc`):
  - `feat/<scope>` — feature nueva (spec)
  - `fix/<scope>` — bug
  - `docs/<scope>` — solo docs
  - `chore/<scope>` — infraestructura (CI, tooling, schemas)
- Commits atómicos dentro de la rama: `<type>(<scope>): <desc>` (~50 chars, imperativo, minúsculas, sin punto final).
  - `<type>`: `feat`, `fix`, `docs`, `test`, `refactor`, `chore`.
  - `<scope>`: `pack`, `drift`, `workflow`, `viewer`, `design`, `privacy`, `spec`, `repo`.
- El PR/merge lleva el diff completo de la rama: código + tests + alineación documental.
- **Idioma:**
  - Código, comentarios de código, mensajes de commit, nombres de rama, logs y errores se escriben en **inglés**.
  - La documentación pública de usuario (`README.md` y `README.es.md`) y la UI del visor (`docs/index.html`) mantienen **soporte paralelo en inglés y español** (`EN | ES`).
  - La documentación interna de definición (`docs/definition-flow.md`, `docs/PLAN.md`, `docs/product/`) puede redactarse en español.

## Documentación canónica

- Flujo de definición: [`docs/definition-flow.md`](docs/definition-flow.md) (obligatorio para decisiones y capacidades nuevas).
- Producto (transversal): [`docs/product/functional.md`](docs/product/functional.md) y [`docs/product/technical.md`](docs/product/technical.md).
- Specs vigentes: `docs/product/spec/` o `docs/<modulo>/spec/`, con estado actual en su frontmatter (`draft`, `defined`, `in-progress`, `done`).
- Trabajo activo: [`docs/PLAN.md`](docs/PLAN.md) — *Specs activas* y *Pendiente de especificar*; no es un archivo de historial.
- Ideas sin evaluar: [`docs/ideas.md`](docs/ideas.md); no es documentación canónica y no se implementan sin pasar por el flujo.

## Flujo de trabajo

- Para una solicitud nueva, sigue [`docs/definition-flow.md`](docs/definition-flow.md): extrae intención de la entrada libre, identifica ambigüedades y contexto actual, actualiza la definición funcional/técnica y la spec de capacidad vigente, y presenta la propuesta para aprobación. No conviertas inferencias en decisiones sin aprobación.
- La spec aprobada describe el contrato completo vigente de su capacidad. Actualiza la spec existente cuando cambia una capacidad; no conserves versiones, notas de supersesión ni documentos de tareas temporales. Git conserva el historial.
- La aprobación de la definición no autoriza implementación. Tras la aprobación, cierra la etapa y espera una petición explícita.
- Antes de implementar, confirma el estado `defined` en el frontmatter de la spec y revisa `docs/PLAN.md`. Con autorización explícita, crea rama y `PLAN.md` raíz, cambia la spec a `in-progress` y ejecuta los pasos de verificación y cierre.
- Todo token de diseño, primitiva UI o patrón transversal de interacción y accesibilidad vive en `docs/product/spec/design-system.md` y `design-tokens.json`.

## Alcance de cambios

- Antes de editar, resume el objetivo solicitado y declara los archivos que prevés modificar; identifica también lo que queda fuera de alcance.
- Haz el cambio mínimo que satisface el objetivo. No amplíes el alcance ni cambies comportamiento o UI no solicitados sin autorización explícita.
- Antes de cerrar, compara los cambios realizados con el alcance acordado.

## Verificación y documentación

- Ejecuta los scripts y tests relevantes tras los cambios (`python3 poc/build_sample_pack.py`, `python3 poc/evaluate_workflow.py`, `python3 poc/check_drift.py`); no declares un resultado que no hayas comprobado.
- Mantén código, tests, visor y definición vigente alineados; no dejes decisiones anteriores ni registros de cierre en documentos canónicos.
