# Trabajo activo de definición e implementación

Este archivo es el registro de trabajo **actual**, no un catálogo de features ni un historial. Tiene dos secciones: lo que ya tiene spec activa y lo que está comprometido pero todavía no tiene spec.

## Reglas

- **Specs activas:** solo specs que existan en el árbol y estén en `draft`, `defined` o `in-progress`. Una fila por spec; el estado se consulta en su frontmatter y no se duplica aquí. Al cerrar una spec, se quita su fila.
- **Pendiente de especificar:** trabajo **aceptado sin spec**. Cada fila dice qué falta, qué documentos lo enmarcan y el próximo paso. No tiene estado: es “pendiente de especificar”.
- **Ciclo de vida del trabajo:** una idea no comprometida vive en [`ideas.md`](ideas.md); si se acepta, entra en *Pendiente de especificar*; cuando se escribe su spec pasa a *Specs activas*; cuando se cierra, sale de *Specs activas*.
- Sin fechas, informes de avance, commits ni descripciones de trabajo terminado.

## Specs activas

| Spec | Próximo paso |
|---|---|
| [`product/spec/design-system.md`](product/spec/design-system.md) | T1/T2/T3/T5 verificados en navegador (33/33 checks); T4 pendiente de decidir la cláusula de bordes R3 (tokens vs spec) para cerrar |

## Pendiente de especificar

| Trabajo | Documentos que lo enmarcan | Próximo paso |
|---|---|---|
| **Pack Compiler — conectores XML deterministas (Q1).** Conectores reales contra la API/feeds del BOE Consolidado, EUR-Lex y Akoma Ntoso con validación de esquema `spec/pack_schema.sql`. | [`product/technical.md`](product/technical.md), `spec/pack_schema.sql` | Especificar `docs/product/spec/pack-compiler.md` al iniciar Q1. |
| **Privacy Shield — integración `antiquarIO` en Linux/Docker (Q1).** Desacoplar `antiquarIO` de `mlx` para extracción local y seudonimización PII antes de consultar modelos externos. | [`product/technical.md`](product/technical.md) | Especificar `docs/product/spec/privacy-shield.md` al iniciar Q1. |
| **Workflow Engine — evaluador completo y Golden Suites (Q2).** Soporte de cómputo real de plazos (días hábiles/naturales, festivos) y suite de regresión multi-caso. | [`product/functional.md`](product/functional.md), `spec/workflow_schema.json` | Especificar `docs/product/spec/workflow-engine.md` tras estabilizar el esquema v1.0. |
