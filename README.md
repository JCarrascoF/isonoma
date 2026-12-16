# Isonoma

> **English** | [Español](README.es.md)  
> **Architecture Specification & Working Seed PoC for Mozilla Fellowship 2027–2028**  
> **Live Interactive Viewer:** [https://jcarrascof.github.io/isonoma/](https://jcarrascof.github.io/isonoma/) *(static GitHub Pages build from `docs/index.html`)*

**Isonoma** *(from Greek ἰσονομία + -νόμος)* is open, model-agnostic, self-hostable public digital infrastructure that turns overlapping multi-tier regulations and administrative procedures into verifiable, reform-aware **SQLite Open Legal Graph Packs**.

---

## Why Isonoma Exists (Dual-Mode Sovereignty)

Everyday citizens and small civil-society organizations (consumer associations, tenant unions, neighborhood groups, university legal clinics) face a triple asymmetry:

1. **Multi-tier complexity:** Resolving a single everyday dispute often depends on how EU directives, national statutes, regional rules, municipal ordinances, and public doctrine interact.
2. **Procedural opacity:** Citizens lose valid claims not on the merits, but because they cannot navigate filing organs, deadlines, administrative silence rules, or appeal avenues.
3. **Broken AI defaults:** Plain-RAG legal chatbots hallucinate articles, mix jurisdictions, and force users to upload sensitive personal records to opaque commercial clouds.

Isonoma is designed around **two complementary modes on the exact same open stack**:

- **For autonomous self-hosters:** Run your own instance at home with zero third-party gatekeepers to obtain a verifiable legal footing for knowing your rights, duties, and next procedural steps.
- **For independent or decentralized community nodes:** Associations, legal clinics, and collectives host public instances so non-technical citizens can navigate rules and procedures straight from a browser—with local PII stripping before any external model is consulted.

---

## 4-Layer Architecture

```mermaid
flowchart TB
    subgraph L1["Layer 1 · Open Legal Graph Pack Compiler (.sqlite)"]
        S1["Official XML Gazettes\n(Akoma Ntoso / EUR-Lex / BOE)"]
        S2["Municipal Ordinances PDF\n(Assisted & Human-Audited)"]
        S3["Open Precedents & Doctrine\n(CURIA, Ombudsman / Defensor del Pueblo)"]
        PACK[("Open Legal Graph Pack (.sqlite)\nVerbatim text + FTS5 + Typed Graph + SHA-256")]
        S1 & S2 & S3 --> PACK
    end

    subgraph L2["Layer 2 · Maintenance & Declarative Workflows"]
        DRIFT["Regulatory Drift Monitor\n(Detects gazette reforms via SHA-256)"]
        FLOW["Declarative Workflow Engine\n(Audited JSON/YAML state machines + Golden Cases)"]
        PACK --> DRIFT
        PACK --> FLOW
    end

    subgraph L3["Layer 3 · Integrated Privacy Shield (antiquarIO)"]
        PRIV["antiquarIO (Linux / Docker Core)\nLocal OCR + NER/Regex Pseudonymization + PDF Redaction"]
    end

    subgraph L4["Layer 4 · Self-Hosted Civic Hub (Docker + Web + MCP)"]
        UI["Zero-Jargon Guided Intake & Visual Explorer\nMulti-tier regulatory tree + Step-by-step roadmap"]
        MCP["Open MCP Server / REST API\nZero-hallucination verbatim grounding for any LLM"]
    end

    FLOW & DRIFT --> UI
    PACK --> MCP
    PRIV -- "Redacted facts" --> UI
    PRIV -- "Clean context" --> MCP
```

---

## Repository Structure

```text
isonoma/
├── LICENSE                        # MIT License
├── README.md                      # Architecture specification & PoC guide
├── spec/
│   ├── pack_schema.sql            # SQLite DDL: sources, normative_units, FTS5, edges, reform_checks
│   └── workflow_schema.json       # JSON Schema (2020-12) for audited procedural state machines
├── poc/
│   ├── fixtures/
│   │   ├── boe_ley39_2015_extract.xml      # Consolidated BOE XML (Ley 39/2015, BOE-A-2015-10565)
│   │   ├── boe_ley39_2015_reformed.xml     # Simulated gazette reform for SHA-256 drift testing
│   │   ├── municipal_ordinance_extract.json # Assisted/audited Madrid municipal ordinance extract
│   │   ├── open_doctrine_ombudsman.json     # Open doctrine node on indeterminate legal terms
│   │   └── workflow_admin_claim.json       # Declarative citizen claim workflow + 4 golden cases
│   ├── pack_utils.py              # Shared XML & canonical SHA-256 helpers (stdlib only)
│   ├── build_sample_pack.py       # Compiles fixtures into poc/sample_admin_pack.sqlite
│   ├── evaluate_workflow.py       # Runs deterministic state machine & golden regression tests
│   ├── check_drift.py             # Compares SQLite SHA-256 hashes against incoming XML updates
│   └── test_check_drift_apply.py  # Regression test for check_drift --apply (temp pack copy)
└── docs/
    └── index.html                 # Self-contained interactive viewer for GitHub Pages
```

---

## Quickstart (Working Seed PoC — Python Stdlib Only)

Requires **Python 3.9+** with zero external dependencies (`sqlite3`, `xml.etree.ElementTree`, `hashlib`, `json`).

```bash
# 1. Compile the Open Legal Graph Pack (.sqlite)
python3 poc/build_sample_pack.py

# 2. Run the declarative workflow evaluator and all 4 golden regression cases
python3 poc/evaluate_workflow.py

# 3. Inspect a specific citizen case with verbatim statutory citations
python3 poc/evaluate_workflow.py --case gc_positive_silence_private_license

# 4. Run the Regulatory Drift Monitor against a simulated BOE XML reform
python3 poc/check_drift.py

# 5. Run the drift --apply regression test (uses a temp pack copy; committed pack untouched)
python3 poc/test_check_drift_apply.py

# 6. (Optional) Persist drift findings into a COPY of the pack
#    (the committed sample_admin_pack.sqlite is a read-only snapshot)
cp poc/sample_admin_pack.sqlite /tmp/pack.sqlite
python3 poc/check_drift.py --db /tmp/pack.sqlite --apply
```

To explore the visual prototype locally, open `docs/index.html` directly in any browser.

---

## 12-Month Fellowship Roadmap (June 2027 – May 2028)

| Quarter | Engineering Focus | Verifiable Deliverables |
|---|---|---|
| **Q1** *(Jun–Aug 2027)* | **Cross-Platform Privacy Core & `.sqlite` Compiler** | Decouple `antiquarIO` from macOS/MLX for Linux/CPU/Docker; publish Open Legal Graph Pack v1.0 spec; deterministic XML connectors (`Akoma Ntoso`, `EUR-Lex`, `BOE`), assisted municipal PDF pipeline, and SHA-256 drift monitor. |
| **Q2** *(Sep–Nov 2027)* | **Declarative Workflow Engine & Precedent Linking** | Human-auditable JSON/YAML state-machine evaluator (deadlines, silence rules, hierarchy checks) with Golden Test suites; open-precedent linking for indeterminate legal concepts. |
| **Q3** *(Dec 2027–Feb 2028)* | **Self-Hosted Civic Hub & Visual Explorer** | Turnkey `docker compose` stack (Web UI + REST API + MCP server) with zero-jargon guided intake, local PII stripping, interactive regulatory trees, and step-by-step procedural roadmaps. |
| **Q4** *(Mar–May 2028)* | **Civil-Society Pilots & Replication Kit** | 1–2 audited multi-tier Legal Packs (EU/Spain consumer rights & local administrative procedure); usability pilots with 2–3 legal clinics / consumer groups; open replication guide. |

### Explicit Non-Goals (Anti-Hype Boundary)

- No Lean 4 or unattended LLM "auto-formalization" of entire legal codes.
- No scraping of closed or CAPTCHA-gated portals (only open official gazettes and reusable public doctrine).
- No binding legal advice—Isonoma provides verbatim statutory navigation, structural visualization, and audited procedural roadmaps.

---

## Related Open-Source Primitives

Isonoma builds on existing MIT/Apache-2.0 tools by [@JCarrascoF](https://github.com/JCarrascoF):

- [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) — Local PDF/VLM parser, NER anonymizer, and MCP server.
- [`baseeker`](https://github.com/JCarrascoF/baseeker) — Hybrid SQLite (`FTS5` + vector) search and reference graph engine.
- [`khora`](https://github.com/JCarrascoF/khora) — Human-centered, non-technical PWA interface patterns.
- [`path`](https://github.com/JCarrascoF/path) — Self-hosted Docker platform with MCP integration.

## License

[MIT](LICENSE)
