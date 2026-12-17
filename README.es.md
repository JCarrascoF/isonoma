# Isonoma: Hacer las leyes accesibles y comprensibles para cualquier ciudadano

> [English](README.md) | **Español**  
> **Especificación de Arquitectura y PoC Semilla Funcional — Mozilla Fellowship 2027–2028**  
> **Visor Interactivo en Vivo:** [https://jcarrascof.github.io/isonoma/](https://jcarrascof.github.io/isonoma/) *(publicación estática en GitHub Pages desde `docs/index.html`)*

**Isonoma** *(del griego ἰσονομία + -νόμος)* es un sistema abierto, agnóstico del modelo y auto-hospedable que ayuda a cualquier persona sin formación jurídica a consultar y comprender qué normas y procedimientos administrativos aplican a una situación real, aportar y anonimizar localmente la documentación de su caso y apoyarse en cualquier IA con **máxima veracidad normativa** y **privacidad total**.

Bajo el capó, Isonoma compila normativa multi-nivel solapada y procedimientos auditados en **Open Legal Graph Packs (`.sqlite`)** verificables y sensibles a reformas, evitando que los asistentes de IA o las guías ciudadanas inventen artículos, mezclen jurisdicciones o pasen por alto cambios en boletines oficiales.

---

## Por qué existe Isonoma

Revisar qué leyes aplican a tu situación, si siguen vigentes, qué jerarquía o solapamientos existen entre normas, qué dice la jurisprudencia y doctrina pública y qué trámites y plazos rigen un escrito es un ejercicio **100 % legal de autosuficiencia e iniciativa ciudadana** al que cualquier persona tiene derecho por sí misma. Sin embargo, en la práctica un ciudadano de a pie choca contra **tres barreras estructurales**:

1. **Léxico y forma jurídica:** Derechos, deberes y excepciones quedan ocultos tras redacciones técnicas densas, remisiones cruzadas y conceptos jurídicos indeterminados (*«perjuicio grave al interés general»*) difíciles de interpretar sin formación previa.
2. **Jerarquía y solapamiento normativo multi-nivel:** Un mismo problema cotidiano depende de cómo interactúan directivas de la UE, leyes estatales, normativa autonómica, ordenanzas municipales y jurisprudencia o doctrina pública, mientras las reformas en boletines oficiales modifican artículos de base silenciosamente.
3. **Asimetría de tiempo, recursos y fallos de la IA actual:** Muchas personas pierden reclamaciones legítimas por trampas procedimentales (órgano competente, plazos estrictos, silencio administrativo), mientras los chatbots genéricos inventan citas legales y obligan a subir expedientes con datos personales sensibles a nubes comerciales.

### Autosuficiencia ciudadana — No es consejo jurídico vinculante

Isonoma ayuda a saltar las primeras barreras de **investigación normativa, comprensión procedimental y preparación inicial del ciudadano**. **No constituye consejo jurídico vinculante (*not legal advice*)** ni sustituye en ningún caso la opción de acudir a un abogado o profesional especializado cuando sea necesario; permite entender dónde estás parado, ordenar hechos verificables y actuar —o llegar a la consulta profesional— con claridad.

### Quién opera Isonoma (el mismo stack abierto)

- **Individuos (*self-hosters*):** Ejecutan Isonoma en su propio equipo o servidor doméstico sin terceros para investigar qué normas aplican, anonimizar sus documentos en local y preparar sus siguientes pasos.
- **Asociaciones, periodistas e instancias públicas:** Asociaciones de consumidores, asociaciones de prensa, sindicatos de inquilinos, colectivos vecinales o instituciones orientadas al ciudadano pueden desplegar nodos compartidos para que personas sin conocimientos técnicos y periodistas de investigación consulten trámites y descarguen dossieres limpios desde el navegador.

### El origen real: de la autodefensa ciudadana a la herramienta

Isonoma no nació en un laboratorio, sino tras años ejerciendo derechos por cuenta propia: desde una reclamación transfronteriza ante el Centro Europeo del Consumidor por un teléfono defectuoso y recurrir una multa de tráfico fuera de plazo, hasta **cinco años de escritos y reclamaciones ante el Ayuntamiento de Madrid**.

Al intentar pasar todo el expediente de esos cinco años—reclamaciones, respuestas del Ayuntamiento, documentación de licencias, PDFs escaneados y fotos—a herramientas como **NotebookLM** para fundamentar el caso ante una instancia superior, aparecieron dos muros inmediatos:
1. **El muro de la privacidad:** Los documentos e imágenes arrastran nombres, DNI, direcciones y metadatos que no pueden subirse en crudo a nubes comerciales —mientras que un hardware doméstico modesto no puede ejecutar modelos frontera en local. De esa necesidad nació [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) para convertir y anonimizar pruebas en local antes de consultar nada.
2. **El muro de la veracidad legal:** La IA generalista sigue inventando artículos, desconoce ordenanzas municipales o mezcla normas derogadas. **Isonoma** cierra el círculo anclando cada consulta en normativa oficial verificable y actualizada, y exportando un dossier limpio y anonimizado listo para cualquier IA local o externa.

---

## Arquitectura en 4 capas y triple conexión con IA

```mermaid
flowchart TB
    subgraph L1["Capa 1 · Cimiento Verificable Anti-Alucinaciones (.sqlite)"]
        S1["Boletines Oficiales XML\n(Akoma Ntoso / EUR-Lex / BOE)"]
        S2["Ordenanzas Locales PDF\n(Ingesta asistida y auditada)"]
        S3["Jurisprudencia y Doctrina Pública\n(CURIA, Defensor del Pueblo, TS)"]
        PACK[("Open Legal Graph Pack (.sqlite)\nTexto literal + FTS5 + Grafo jerarquía/solapamiento + SHA-256")]
        S1 & S2 & S3 --> PACK
    end

    subgraph L2["Capa 2 · Monitor de Reformas, Jerarquía y Procedimientos"]
        DRIFT["Regulatory Drift Monitor\n(Detecta reformas en boletines por SHA-256)"]
        FLOW["Motor Declarativo de Jerarquía y Procedimientos\n(Máquinas de estado auditadas + Plazos + Golden Cases)"]
        PACK --> DRIFT
        PACK --> FLOW
    end

    subgraph L3["Capa 3 · Preparación de Pruebas y Privacidad Local (antiquarIO)"]
        DOCS["Pruebas y Documentos del Caso\n(Notificaciones, escritos, contratos, PDFs escaneados)"]
        PRIV["antiquarIO (Núcleo Local Linux / Docker)\nConversión a Markdown óptimo para IA + Anonimización PII total"]
        DOCS --> PRIV
    end

    subgraph L4["Capa 4 · Interfaz Ciudadana sin Jerga y Triple Salida hacia IA"]
        UI["Guía Ciudadana en Lenguaje Llano y Visor Verificable\nConsulta guiada + Base legal multi-nivel + Itinerario paso a paso"]
        OUT1["1 · Modelo Local\n(Hardware propio, cero llamadas externas)"]
        OUT2["2 · IA Externa vía API / Open MCP\n(Envía solo contexto anonimizado + artículos literales)"]
        OUT3["3 · Clean Case Bundle portable (.md)\n(Relato y pruebas 100% anonimizados + ley literal y plazos\npara NotebookLM, ChatGPT, Claude — sin API keys)"]
    end

    FLOW & DRIFT --> UI
    PRIV -- "Pruebas anonimizadas listas para IA" --> UI
    UI & PACK --> OUT1
    UI & PACK --> OUT2
    UI & PACK --> OUT3
```

1. **Capa 1 — Open Legal Graph Packs (`.sqlite`):** El cimiento técnico verificable (`spec/pack_schema.sql`), que almacena texto oficial literal, hashes de integridad `SHA-256`, búsqueda `FTS5` y aristas multi-nivel tipadas (`implements`, `cites`, `interprets`, `supersedes`).
2. **Capa 2 — Monitor de Reformas y Motor Procedimental:** Detección determinista por `SHA-256` de cambios en boletines oficiales (`poc/check_drift.py`) combinada con máquinas de estado auditadas por humanos, reglas de silencio administrativo y cómputo de plazos (`spec/workflow_schema.json`).
3. **Capa 3 — Aportación de Pruebas y Privacidad Local (`antiquarIO`):** Permite adjuntar documentación real del caso (notificaciones municipales, justificantes de registro, contratos, PDFs escaneados), convertirla a Markdown limpio y estructurado óptimo para IA y **anonimizar por completo los datos personales en local** antes de salir hacia ningún tercero.
4. **Capa 4 — Guía Ciudadana y Triple Vía de Conexión con IA:** Interfaz sin jerga jurídica conectada a tres salidas seguras hacia IA:
   - **Modelo local:** Inferencia directa en hardware propio con autonomía offline completa.
   - **Conexión por API / Open MCP:** Conecta modelos externos enviando *únicamente* hechos anonimizados junto con artículos literales vigentes y estados procedimentales auditados.
   - **Descarga de *Clean Case Bundle* (`.md` / dossier portable autocontenido):** Empaqueta el relato y las pruebas ya convertidas y 100 % anonimizadas junto con los artículos literales aplicables, metadatos `SHA-256`, condiciones y plazos, listo para subir o pegar en NotebookLM, Claude, ChatGPT o cualquier servicio externo sin API keys ni pérdida de privacidad.

---

## Estructura del repositorio

```text
isonoma/
├── LICENSE                        # Licencia MIT
├── README.md                      # Documentación en inglés
├── README.es.md                   # Documentación en español
├── AGENTS.md                      # Convenciones del repo: ramas, commits, flujo de definición
├── design-tokens.json             # Tokens de diseño UI canónicos (spec design-system)
├── spec/
│   ├── pack_schema.sql            # DDL SQLite: sources, normative_units, FTS5, edges, reform_checks
│   └── workflow_schema.json       # JSON Schema (2020-12) para máquinas de estado procedimentales
├── poc/
│   ├── fixtures/
│   │   ├── boe_ley39_2015_extract.xml       # XML BOE Consolidado (Ley 39/2015, BOE-A-2015-10565)
│   │   ├── boe_ley39_2015_reformed.xml      # Reforma simulada para probar detección SHA-256
│   │   ├── municipal_ordinance_extract.json # Extracto asistido/auditado de ordenanza de Madrid
│   │   ├── open_doctrine_ombudsman.json     # Nodo de doctrina pública sobre conceptos indeterminados
│   │   ├── workflow_admin_claim.json        # Flujo declarativo ciudadano + 4 golden cases
│   │   ├── consumo_trlgdcu_eu_extract.json # Extracto TRLGDCU + Directiva (UE) 2019/771 sobre garantía y compraventa
│   │   ├── workflow_consumo.json           # Flujo de garantía y cargos impuestos + 2 golden cases
│   │   ├── arrendamientos_lau_extract.json # Extracto LAU Ley 29/1994 + reforma Ley 12/2023 de honorarios
│   │   ├── workflow_arrendamientos.json    # Flujo de honorarios de inmobiliaria + 1 golden case
│   │   ├── ruido_lph_ordenanza_extract.json # Extracto LPH + ordenanza municipal de ruido vecinal
│   │   └── workflow_propiedad-horizontal-y-ordenanzas.json # Flujo de ruido vecinal + 1 golden case
│   ├── pack_utils.py              # Utilidades compartidas XML y SHA-256 (solo stdlib)
│   ├── build_sample_pack.py       # Compila los 4 packs por ámbito legal (.sqlite); sincroniza datos del visor
│   ├── evaluate_workflow.py       # Ejecuta la máquina de estados y las suites golden de los 4 packs
│   ├── check_drift.py             # Compara hashes SHA-256 frente a actualizaciones XML
│   ├── test_check_drift_apply.py  # Test de regresión de check_drift --apply (copia temporal del pack)
│   ├── sample_admin_pack.sqlite   # Pack compilado: procedimiento administrativo
│   ├── sample_consumo_pack.sqlite # Pack compilado: consumo
│   ├── sample_arrendamientos_pack.sqlite # Pack compilado: arrendamientos urbanos
│   └── sample_propiedad-horizontal-y-ordenanzas_pack.sqlite # Pack compilado: propiedad horizontal y ruido
└── docs/
    ├── product/
    │   ├── functional.md          # Definición funcional del producto (transversal)
    │   ├── technical.md           # Definición técnica del producto (transversal)
    │   └── spec/
    │       ├── design-system.md   # Tokens de diseño, primitivas UI y accesibilidad
    │       ├── guided-intake.md   # Entrada guiada multi-ámbito y enrutamiento a packs
    │       └── pack-settings.md   # Ajustes del visor de packs (banda de packs, filtros)
    ├── definition-flow.md         # Flujo canónico de definición (ciclo de vida de specs)
    ├── ideas.md                   # Ideas sin evaluar
    ├── PLAN.md                    # Trabajo activo (specs activas y pendientes)
    └── index.html                 # Guía ciudadana autocontenida (EN / ES), visor normativo de packs, vista previa de anonimización local, exportación Clean Case Bundle (.md) y grafo
```

---

## Arranque rápido (PoC Semilla — Solo librería estándar de Python)

Requiere **Python 3.9+** sin dependencias externas (`sqlite3`, `xml.etree.ElementTree`, `hashlib`, `json`).

```bash
# 1. Compilar los 4 Open Legal Graph Packs (.sqlite) y sincronizar los datos del visor en docs/index.html
python3 poc/build_sample_pack.py

# 2. Ejecutar el evaluador determinista de flujos y los 8 golden cases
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

Para explorar el prototipo interactivo ciudadano en local —incluyendo **entrada guiada en lenguaje llano**, **vista previa local de anonimización de pruebas estilo `antiquarIO`** y **descarga en 1 clic del *Clean Case Bundle* (`.md`)**— abre `docs/index.html` directamente en cualquier navegador.

---

## Hoja de ruta del Fellowship (12 meses: Junio 2027 – Mayo 2028)

| Trimestre | Foco de Ingeniería | Entregables Verificables |
|---|---|---|
| **Q1** *(Jun–Ago 2027)* | **Cimiento Legal: Ingesta, Jerarquía y Vigencia** | Conectores a boletines XML oficiales (`Akoma Ntoso`, `EUR-Lex`, `BOE`), ordenanzas locales y jurisprudencia pública para empaquetar leyes en `.sqlite` portables conservando títulos, artículos, jerarquía/solapamientos, procedimientos/plazos y monitor `SHA-256` de reformas. |
| **Q2** *(Sep–Nov 2027)* | **Pruebas del Caso y Privacidad Local en Linux/Docker** | Desacoplar `antiquarIO` de macOS/MLX para Linux/CPU/Docker e integrarlo para subir documentos del caso (escritos, notificaciones, PDFs escaneados, imágenes), convertirlos a Markdown óptimo para IA y anonimizarlos por completo en local. |
| **Q3** *(Dic 2027–Feb 2028)* | **Herramienta Ciudadana sin Jerga y Triple Salida de IA** | Stack `docker compose` llave en mano para individuos e instancias ciudadanas/de prensa/públicas con consulta en lenguaje llano, navegación legal/procedimental junto a pruebas anonimizadas y **triple salida hacia IA**: modelo local, API / servidor Open MCP y exportación de *Clean Case Bundle (`.md`)*. |
| **Q4** *(Mar–May 2028)* | **Validación Real y Guías de Adaptación** | 1–2 paquetes normativos multi-nivel auditados (consumo UE/España, vivienda y procedimiento administrativo local); validación real con ciudadanía junto a 2–3 asociaciones ciudadanas, de consumidores o de prensa; guías abiertas de replicación y adaptación jurisdiccional. |

### Qué dejamos deliberadamente fuera

- **No es consejo jurídico vinculante ni sustituye acudir a un abogado:** Isonoma facilita la autosuficiencia legítima, comprensión normativa y preparación inicial del ciudadano sobre fuentes oficiales literales; acudir a asesoramiento profesional sigue siendo siempre una opción abierta.
- **Sin Lean 4 ni «autoformalización mágica» desatendida** de códigos legales completos mediante LLMs.
- **Sin *scraping* de portales cerrados o con CAPTCHA** (únicamente boletines oficiales abiertos y jurisprudencia/doctrina pública reutilizable).

---

## Primitivas Open-Source relacionadas

Isonoma se apoya en herramientas MIT/Apache-2.0 ya publicadas por [@JCarrascoF](https://github.com/JCarrascoF):

- [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) — Parser local PDF/VLM, anonimizador NER y servidor MCP.
- [`baseeker`](https://github.com/JCarrascoF/baseeker) — Búsqueda híbrida SQLite (`FTS5` + vectorial) y grafo de referencias.
- [`khora`](https://github.com/JCarrascoF/khora) — Patrones de interfaz PWA centrada en personas no técnicas.
- [`path`](https://github.com/JCarrascoF/path) — Plataforma web Docker *self-hosted* con integración MCP.

## Licencia

[MIT](LICENSE)
