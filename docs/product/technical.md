# Isonoma — Definición Técnica de Producto

## 1. Arquitectura en 4 capas

1. **Capa 1 — Open Legal Graph Packs (`.sqlite`):** esquema definido en [`spec/pack_schema.sql`](../../spec/pack_schema.sql) con `sources`, `normative_units` (texto literal + `content_sha256`), índice `normative_fts` (FTS5), grafo dirigido tipado `edges` y registro `reform_checks`.
2. **Capa 2 — Mantenimiento y Flujos Declarativos:** detector determinista de reformas por `sha256` (`poc/check_drift.py`) y máquinas de estado auditadas por humanos según [`spec/workflow_schema.json`](../../spec/workflow_schema.json) con suites de `golden_cases`.
3. **Capa 3 — Escudo de Privacidad (`antiquarIO`):** extracción local y limpieza de PII antes de cualquier consulta externa (planificado Q1).
4. **Capa 4 — Visor Cívico y API/MCP:** prototipo estático autocontenido en [`docs/index.html`](../index.html) (GitHub Pages) y futuro hub `docker compose` con servidor MCP.

## 2. Sistema de diseño y coherencia UI/UX

Todos los tokens visuales, escala neutra, tipografía, espaciado, radios y reglas de revelación progresiva e internacionalización (`EN | ES`) se rigen por [`spec/design-system.md`](spec/design-system.md) y [`design-tokens.json`](../../design-tokens.json).
