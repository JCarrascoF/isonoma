# Isonoma — Definición Técnica de Producto

## 1. Arquitectura en 4 capas

1. **Capa 1 — Open Legal Graph Packs (`.sqlite`):** esquema definido en [`spec/pack_schema.sql`](../../spec/pack_schema.sql) con `sources`, `normative_units` (texto literal + `content_sha256`), índice `normative_fts` (FTS5), grafo dirigido tipado `edges` y registro `reform_checks`.
2. **Capa 2 — Mantenimiento y Flujos Declarativos:** detector determinista de reformas por `sha256` (`poc/check_drift.py`) y máquinas de estado auditadas por humanos según [`spec/workflow_schema.json`](../../spec/workflow_schema.json) con suites de `golden_cases`.
3. **Capa 3 — Preparación de Pruebas y Escudo de Privacidad (`antiquarIO`):** conversión local de documentos del caso a Markdown estructurado óptimo para IA y anonimización completa de PII antes de cualquier consulta externa (vista previa determinista en navegador en el PoC estático; núcleo Linux/Docker OCR/NER en Q1).
4. **Capa 4 — Guía Ciudadana y Triple Conexión con IA:** prototipo estático autocontenido en [`docs/index.html`](../index.html) (GitHub Pages) con exportación portable de *Clean Case Bundle (`.md`)*, y stack `docker compose` (Q3) con conexión a modelo local, API / servidor Open MCP y exportación de dossier limpio.

## 2. Sistema de diseño y coherencia UI/UX

Todos los tokens visuales, escala neutra, tipografía, espaciado, radios y reglas de revelación progresiva e internacionalización (`EN | ES`) se rigen por [`spec/design-system.md`](spec/design-system.md) y [`design-tokens.json`](../../design-tokens.json).
