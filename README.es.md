# Isonoma

> [English](README.md) | **Español**  
> **Especificación de Arquitectura y PoC Semilla Funcional para Mozilla Fellowship 2027–2028**  
> **Visor Interactivo en Vivo:** [https://jcarrascof.github.io/isonoma/](https://jcarrascof.github.io/isonoma/) *(publicación estática en GitHub Pages desde `docs/index.html`)*

**Isonoma** *(del griego ἰσονομία + -νόμος)* es una infraestructura pública digital abierta, agnóstica del modelo y *self-hosted* que transforma normativa multi-nivel y procedimientos administrativos en **Open Legal Graph Packs (`.sqlite`)** verificables y sensibles a reformas.

---

## Por qué existe Isonoma (Soberanía en dos modos)

La ciudadanía y las pequeñas organizaciones civiles (asociaciones de consumidores, colectivos vecinales, sindicatos de inquilinos, clínicas jurídicas universitarias) sufren una triple asimetría:

1. **Complejidad multi-territorio:** Un mismo problema cotidiano depende de cómo interactúan directivas europeas, leyes estatales, normativa autonómica, ordenanzas municipales y doctrina pública.
2. **Opacidad procedimental:** Muchas personas pierden reclamaciones legítimas no por falta de razón, sino por desconocer el órgano competente, los plazos, el silencio administrativo o la vía de recurso.
3. **Fallo de la IA actual:** Los chatbots legales con RAG plano inventan artículos, mezclan jurisdicciones y obligan a subir expedientes con datos personales sensibles a nubes comerciales opacas.

Isonoma propone **dos modos complementarios sobre exactamente el mismo stack abierto**:

- **Para *self-hosters* autónomos:** Levantar tu propia instancia en casa o en un servidor propio, sin intermediarios ni terceros, para contar con una base jurídica verificable sobre tus derechos, deberes y pasos a seguir.
- **Para nodos independientes o descentralizados:** Asociaciones, clínicas jurídicas y colectivos mantienen nodos públicos para que cualquier persona sin conocimientos técnicos pueda consultar reglas y trámites desde el navegador, con limpieza local de datos personales (PII) antes de consultar ningún modelo externo.

---

## Arquitectura en 4 capas

```mermaid
flowchart TB
    subgraph L1["Capa 1 · Compilador y Paquetes Abiertos (.sqlite)"]
        S1["Fuentes XML Oficiales\n(Akoma Ntoso / EUR-Lex / BOE)"]
        S2["Ordenanzas Locales PDF\n(Ingesta asistida y auditada)"]
        S3["Precedentes y Doctrina Abierta\n(CURIA, Defensor del Pueblo, TS)"]
        PACK[("Open Legal Graph Pack (.sqlite)\nTexto literal + FTS5 + Grafo tipado + SHA-256")]
        S1 & S2 & S3 --> PACK
    end

    subgraph L2["Capa 2 · Mantenimiento y Flujos Declarativos"]
        DRIFT["Regulatory Drift Monitor\n(Detecta reformas en boletines por SHA-256)"]
        FLOW["Motor Declarativo de Flujos\n(Máquinas de estado JSON/YAML auditadas + Golden Cases)"]
        PACK --> DRIFT
        PACK --> FLOW
    end

    subgraph L3["Capa 3 · Escudo de Privacidad Integrado (antiquarIO)"]
        PRIV["antiquarIO (Núcleo Linux / Docker)\nOCR local + Seudonimización NER/Regex + Redacción PDF"]
    end

    subgraph L4["Capa 4 · Hub Cívico Auto-hospedable (Docker + Web + MCP)"]
        UI["Entrada Guiada sin Jerga y Explorador Visual\nÁrbol normativo multi-nivel + Hoja de ruta paso a paso"]
        MCP["Servidor MCP / API REST Abierta\nAnclaje literal cero-alucinaciones para cualquier LLM"]
    end

    FLOW & DRIFT --> UI
    PACK --> MCP
    PRIV -- "Hechos sin PII" --> UI
    PRIV -- "Contexto limpio" --> MCP
```

---

## Estructura del repositorio

```text
isonoma/
├── LICENSE                        # Licencia MIT
├── README.md                      # Documentación en inglés
├── README.es.md                   # Documentación en español
├── spec/
│   ├── pack_schema.sql            # DDL SQLite: sources, normative_units, FTS5, edges, reform_checks
│   └── workflow_schema.json       # JSON Schema (2020-12) para máquinas de estado procedimentales
├── poc/
│   ├── fixtures/
│   │   ├── boe_ley39_2015_extract.xml       # XML BOE Consolidado (Ley 39/2015, BOE-A-2015-10565)
│   │   ├── boe_ley39_2015_reformed.xml      # Reforma simulada para probar detección SHA-256
│   │   ├── municipal_ordinance_extract.json # Extracto asistido/auditado de ordenanza de Madrid
│   │   ├── open_doctrine_ombudsman.json     # Nodo de doctrina pública sobre conceptos indeterminados
│   │   └── workflow_admin_claim.json        # Flujo declarativo ciudadano + 4 golden cases
│   ├── pack_utils.py              # Utilidades compartidas XML y SHA-256 (solo stdlib)
│   ├── build_sample_pack.py       # Compila las fixtures en poc/sample_admin_pack.sqlite; sincroniza datos del visor
│   ├── evaluate_workflow.py       # Ejecuta la máquina de estados y los tests de regresión
│   ├── check_drift.py             # Compara hashes SHA-256 frente a actualizaciones XML
│   └── test_check_drift_apply.py  # Test de regresión de check_drift --apply (copia temporal del pack)
└── docs/
    └── index.html                 # Visor interactivo autocontenido (EN / ES) para GitHub Pages (bloque UNITS/EDGES generado por el build)
```

---

## Arranque rápido (PoC Semilla — Solo librería estándar de Python)

Requiere **Python 3.9+** sin dependencias externas (`sqlite3`, `xml.etree.ElementTree`, `hashlib`, `json`).

```bash
# 1. Compilar el Open Legal Graph Pack (.sqlite) y sincronizar los datos del visor en docs/index.html
python3 poc/build_sample_pack.py

# 2. Ejecutar el evaluador determinista de flujos y los 4 golden cases
python3 poc/evaluate_workflow.py

# 3. Inspeccionar un caso ciudadano concreto con citas literales
python3 poc/evaluate_workflow.py --case gc_positive_silence_private_license

# 4. Ejecutar el detector de reformas (Regulatory Drift) frente a un XML reformado
python3 poc/check_drift.py

# 5. Ejecutar el test de regresión de check_drift --apply (usa una copia temporal; el pack comprometido queda intacto)
python3 poc/test_check_drift_apply.py

# 6. (Opcional) Persistir los hallazgos de drift en una COPIA del pack
#    (el sample_admin_pack.sqlite comprometido es una instantánea de solo lectura)
cp poc/sample_admin_pack.sqlite /tmp/pack.sqlite
python3 poc/check_drift.py --db /tmp/pack.sqlite --apply
```

Para probar el prototipo visual en local, abre `docs/index.html` directamente en cualquier navegador.

---

## Hoja de ruta del Fellowship (12 meses: Junio 2027 – Mayo 2028)

| Trimestre | Foco de Ingeniería | Entregables Verificables |
|---|---|---|
| **Q1** *(Jun–Ago 2027)* | **Núcleo de Privacidad Linux y Compilador `.sqlite`** | Desacoplar `antiquarIO` de macOS/MLX para Linux/CPU/Docker; publicar especificación v1.0 de *Open Legal Graph Pack*; conectores deterministas (`Akoma Ntoso`, `EUR-Lex`, `BOE`), ingesta asistida de ordenanzas PDF y monitor `sha256` de reformas. |
| **Q2** *(Sep–Nov 2027)* | **Motor de Flujos Declarativos y Precedentes** | Evaluador determinista JSON/YAML de máquinas de estado procedimentales (plazos, silencio, jerarquía) con suites de *Golden Tests*; enlace con doctrina/precedentes públicos abiertos. |
| **Q3** *(Dic 2027–Feb 2028)* | **Hub Cívico Auto-hospedable y Explorador Visual** | Stack `docker compose` llave en mano (Web UI + API REST + servidor MCP) con entrada guiada sin jerga jurídica, limpieza local de PII, árbol normativo interactivo y hoja de ruta paso a paso. |
| **Q4** *(Mar–May 2028)* | **Pilotos con Sociedad Civil y Kit de Replicación** | 1–2 paquetes multi-nivel auditados (derechos de consumo UE/España y procedimiento administrativo local); pilotos reales de usabilidad con 2–3 clínicas jurídicas o asociaciones; guía abierta de replicación. |

### Qué dejamos deliberadamente fuera

- Sin Lean 4 ni «autoformalización mágica» desatendida con LLMs.
- Sin *scraping* de portales cerrados o con CAPTCHA (solo boletines oficiales abiertos y doctrina pública reutilizable).
- Sin asesoramiento legal vinculante: Isonoma ofrece navegación literal, visualización estructural y guías procedimentales auditadas.

---

## Primitivas Open-Source relacionadas

Isonoma se apoya en herramientas MIT/Apache-2.0 ya publicadas por [@JCarrascoF](https://github.com/JCarrascoF):

- [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) — Parser local PDF/VLM, anonimizador NER y servidor MCP.
- [`baseeker`](https://github.com/JCarrascoF/baseeker) — Búsqueda híbrida SQLite (`FTS5` + vectorial) y grafo de referencias.
- [`khora`](https://github.com/JCarrascoF/khora) — Patrones de interfaz PWA centrada en personas no técnicas.
- [`path`](https://github.com/JCarrascoF/path) — Plataforma web Docker *self-hosted* con integración MCP.

## Licencia

[MIT](LICENSE)
