# Isonoma: Making Laws Accessible and Understandable for Everyday Citizens

> **English** | [Español](README.es.md)  
> **Architecture Specification & Working Seed PoC — Mozilla Fellowship 2027–2028**  
> **Live Interactive Viewer:** [https://jcarrascof.github.io/isonoma/](https://jcarrascof.github.io/isonoma/) *(static GitHub Pages build from `docs/index.html`)*

**Isonoma** *(from Greek ἰσονομία + -νόμος)* is an open, model-agnostic, self-hostable system that helps everyday citizens without legal training understand which laws and administrative procedures apply to a real-world situation, prepare and anonymize their own case documents locally, and use AI safely—with **maximum statutory truthfulness** and **total privacy**.

Under the hood, Isonoma compiles overlapping multi-tier regulations and audited procedures into verifiable, reform-aware **SQLite Open Legal Graph Packs (`.sqlite`)** so AI assistants and citizen guides never invent articles, mix jurisdictions, or miss gazette reforms.

---

## Why Isonoma Exists

Checking what laws apply to your situation, whether they are still in force, how rules rank or overlap, what public jurisprudence says, and which procedural steps and deadlines govern a filing is **100% lawful citizen self-reliance**—something every person has the right to do on their own initiative. Yet in practice, everyday citizens face **three structural barriers**:

1. **Legal lexicon & formal structure:** Rights, duties, and exceptions are buried in dense statutory phrasing, cross-references, and indeterminate legal concepts (*"serious harm to public interest"*) that are opaque without training.
2. **Multi-tier hierarchy & regulatory overlap:** A single everyday issue can depend on how EU directives, national statutes, regional laws, municipal ordinances, and public doctrine/jurisprudence interact—while official gazette reforms silently alter base articles.
3. **Asymmetry of time, resources & unsafe AI defaults:** Citizens lose valid claims over procedural traps (wrong filing body, strict deadlines, administrative silence rules), while generic chatbots hallucinate citations and require uploading sensitive personal records to commercial clouds.

### Citizen Self-Reliance — Not Binding Legal Advice

Isonoma lowers the first barriers to **legitimate citizen legal research, comprehension, and initial procedural preparation**. It is **not binding legal advice** and never replaces the option of consulting a qualified lawyer or specialist when needed; instead, it equips people to understand their footing, organize verifiable facts, and act—or arrive at professional counsel—with clarity.

### Who Runs Isonoma (Same Open Stack)

- **Individuals (*self-hosters*):** Run Isonoma on your own machine or home server with zero third-party gatekeepers to research applicable rules, anonymize your documents locally, and prepare your next steps.
- **Associations, journalists & public-interest instances:** Consumer groups, press associations, tenant unions, neighborhood collectives, or public institutions can deploy shared instances so everyday citizens and investigative journalists can navigate rules and prepare clean case bundles straight from a browser.

### Origin: Born from Real Self-Advocacy

Isonoma was not born in a lab—it grew out of years of exercising citizen rights firsthand: from a cross-border European Consumer Centre claim over a defective phone and disputing an out-of-time traffic fine, to **five years of administrative filings before Madrid City Council**.

When trying to feed the whole five-year case file—claims, Council responses, license paperwork, scanned PDFs and photos—into tools like **NotebookLM** to structure the case for a higher authority, two walls appeared immediately:
1. **The privacy wall:** Scanned documents and images carry names, IDs, addresses, and metadata that cannot be uploaded raw to commercial clouds—while modest home hardware cannot run frontier reasoning models locally. That dilemma gave birth to [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) to convert and anonymize records locally first.
2. **The legal-truth wall:** General-purpose AI still hallucinates statutes, misses municipal ordinances, or mixes repealed rules. **Isonoma** completes the loop by grounding every consultation in verifiable, reform-tracked official law and exporting a clean, anonymized dossier ready for any local or external AI.

---

## 4-Layer Architecture & Triple AI Connection

```mermaid
flowchart TB
    subgraph L1["Layer 1 · Verifiable Anti-Hallucination Foundation (.sqlite)"]
        S1["Official XML Gazettes\n(Akoma Ntoso / EUR-Lex / BOE)"]
        S2["Municipal Ordinances PDF\n(Assisted & Human-Audited)"]
        S3["Open Jurisprudence & Doctrine\n(CURIA, Ombudsman / Supreme Court)"]
        PACK[("Open Legal Graph Pack (.sqlite)\nVerbatim text + FTS5 + Hierarchy/Overlap Graph + SHA-256")]
        S1 & S2 & S3 --> PACK
    end

    subgraph L2["Layer 2 · Reform Drift, Hierarchy & Procedural Engine"]
        DRIFT["Regulatory Drift Monitor\n(Detects gazette reforms via SHA-256)"]
        FLOW["Declarative Procedural & Hierarchy Engine\n(Audited state machines + Deadlines + Golden Cases)"]
        PACK --> DRIFT
        PACK --> FLOW
    end

    subgraph L3["Layer 3 · Case Evidence Prep & Local Privacy Shield (antiquarIO)"]
        DOCS["Citizen Case Evidence\n(Notices, filings, contracts, scanned PDFs)"]
        PRIV["antiquarIO (Local Linux / Docker Core)\nConverts to AI-ready Markdown + Full local PII anonymization"]
        DOCS --> PRIV
    end

    subgraph L4["Layer 4 · Zero-Jargon Citizen Hub & Triple AI Output"]
        UI["Plain-Language Citizen Guide & Verifiable Explorer\nSituation intake + Multi-tier legal basis + Step-by-step roadmap"]
        OUT1["1 · Local LLM\n(On-premise hardware, zero external calls)"]
        OUT2["2 · External AI via API / Open MCP\n(Sends only anonymized context + verbatim articles)"]
        OUT3["3 · Portable Clean Case Bundle (.md)\n(100% anonymized facts/evidence + verbatim law & deadlines\nfor NotebookLM, ChatGPT, Claude — no API keys)"]
    end

    FLOW & DRIFT --> UI
    PRIV -- "AI-ready anonymized evidence" --> UI
    UI & PACK --> OUT1
    UI & PACK --> OUT2
    UI & PACK --> OUT3
```

1. **Layer 1 — Open Legal Graph Packs (`.sqlite`):** The verifiable foundation under the hood (`spec/pack_schema.sql`), storing verbatim official articles, `SHA-256` integrity hashes, `FTS5` search, and typed multi-tier edges (`implements`, `cites`, `interprets`, `supersedes`).
2. **Layer 2 — Reform Drift & Procedural Engine:** Deterministic `SHA-256` reform detection against official gazettes (`poc/check_drift.py`) paired with human-audited procedural state machines, silence rules, and deadline checks (`spec/workflow_schema.json`).
3. **Layer 3 — Case Evidence Preparation & Local Privacy (`antiquarIO`):** Lets citizens attach real case records (municipal notices, registry receipts, contracts, scanned PDFs), converts them into clean structured Markdown optimal for AI reasoning, and **anonymizes all personal data locally** before anything can leave the device.
4. **Layer 4 — Citizen Hub & Triple AI Connection:** A zero-jargon web guide paired with three safe ways to leverage AI:
   - **Local model:** Direct inference on local hardware for full offline autonomy.
   - **API / Open MCP connection:** Connects third-party models while transmitting *only* anonymized case facts plus verbatim statutory articles and audited procedural states.
   - **Downloadable *Clean Case Bundle* (`.md` / portable dossier):** Packages the citizen's clean, 100% anonymized narrative and document extracts together with the exact applicable articles in force, `SHA-256` verification metadata, conditions, and deadlines—ready to upload or paste into NotebookLM, Claude, ChatGPT, or any external assistant without API keys or privacy leakage.

---

## Repository Structure

```text
isonoma/
├── LICENSE                        # MIT License
├── README.md                      # Architecture specification & PoC guide
├── README.es.md                   # Spanish documentation
├── AGENTS.md                      # Repo conventions: branching, commits, definition flow
├── design-tokens.json             # Canonical UI design tokens (design-system spec)
├── spec/
│   ├── pack_schema.sql            # SQLite DDL: sources, normative_units, FTS5, edges, reform_checks
│   └── workflow_schema.json       # JSON Schema (2020-12) for audited procedural state machines
├── poc/
│   ├── fixtures/
│   │   ├── boe_ley39_2015_extract.xml      # Consolidated BOE XML (Ley 39/2015, BOE-A-2015-10565)
│   │   ├── boe_ley39_2015_reformed.xml     # Simulated gazette reform for SHA-256 drift testing
│   │   ├── municipal_ordinance_extract.json # Assisted/audited Madrid municipal ordinance extract
│   │   ├── open_doctrine_ombudsman.json     # Open doctrine node on indeterminate legal terms
│   │   ├── workflow_admin_claim.json       # Declarative citizen claim workflow + 4 golden cases
│   │   ├── consumo_trlgdcu_eu_extract.json # TRLGDCU + Directive (EU) 2019/771 warranty & sales extract
│   │   ├── workflow_consumo.json           # Consumer warranty & imposed-fee workflow + 2 golden cases
│   │   ├── arrendamientos_lau_extract.json # LAU Ley 29/1994 + Ley 12/2023 agency-fee reform extract
│   │   ├── workflow_arrendamientos.json    # Urban lease agency-fee workflow + 1 golden case
│   │   ├── ruido_lph_ordenanza_extract.json # LPH + neighbor-noise municipal ordinance extract
│   │   └── workflow_propiedad-horizontal-y-ordenanzas.json # Neighbor-noise workflow + 1 golden case
│   ├── pack_utils.py              # Shared XML & canonical SHA-256 helpers (stdlib only)
│   ├── build_sample_pack.py       # Compiles the 4 legal-domain packs (.sqlite); syncs viewer data
│   ├── evaluate_workflow.py       # Runs the state machine & golden suites across all 4 packs
│   ├── check_drift.py             # Compares SQLite SHA-256 hashes against incoming XML updates
│   ├── test_check_drift_apply.py  # Regression test for check_drift --apply (temp pack copy)
│   ├── sample_admin_pack.sqlite   # Compiled pack: administrative procedure
│   ├── sample_consumo_pack.sqlite # Compiled pack: consumer protection
│   ├── sample_arrendamientos_pack.sqlite # Compiled pack: urban leases
│   └── sample_propiedad-horizontal-y-ordenanzas_pack.sqlite # Compiled pack: condominium & noise
└── docs/
    ├── product/
    │   ├── functional.md          # Functional product definition (transversal)
    │   ├── technical.md           # Technical product definition (transversal)
    │   └── spec/
    │       ├── design-system.md   # Design tokens, UI primitives & a11y patterns
    │       ├── guided-intake.md   # Multi-domain guided intake & pack routing
    │       └── pack-settings.md   # Legal pack viewer settings (pack band, filters)
    ├── definition-flow.md         # Canonical definition flow (spec lifecycle)
    ├── ideas.md                   # Unvetted ideas backlog
    ├── PLAN.md                    # Active work plan (active & pending specs)
    └── index.html                 # Self-contained citizen guide, legal pack viewer, local redaction preview, Clean Case Bundle (.md) export & graph
```

---

## Quickstart (Working Seed PoC — Python Stdlib Only)

Requires **Python 3.9+** with zero external dependencies (`sqlite3`, `xml.etree.ElementTree`, `hashlib`, `json`).

```bash
# 1. Compile the 4 Open Legal Graph Packs (.sqlite) and sync viewer data in docs/index.html
python3 poc/build_sample_pack.py

# 2. Run the declarative workflow evaluator and all 8 golden regression cases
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

To explore the interactive citizen prototype locally—including **plain-language guided intake**, **local `antiquarIO`-style evidence anonymization preview**, and one-click **Clean Case Bundle (`.md`) download**—open `docs/index.html` directly in any browser.

---

## 12-Month Fellowship Roadmap (June 2027 – May 2028)

| Quarter | Engineering Focus | Verifiable Deliverables |
|---|---|---|
| **Q1** *(Jun–Aug 2027)* | **Legal Foundation: Ingestion, Hierarchy & Validity** | Build connectors to official XML gazettes (`Akoma Ntoso`, `EUR-Lex`, `BOE`), local ordinances, and public jurisprudence into portable `.sqlite` packs preserving titles, articles, hierarchy/overlaps, procedures/deadlines, and automated `SHA-256` reform drift detection. |
| **Q2** *(Sep–Nov 2027)* | **Case Evidence & Local Privacy on Linux/Docker** | Decouple `antiquarIO` from macOS/MLX for Linux/CPU/Docker and integrate it to upload case records (filings, notices, scanned PDFs, images), convert them into AI-optimal Markdown, and fully anonymize all personal data locally. |
| **Q3** *(Dec 2027–Feb 2028)* | **Zero-Jargon Citizen Hub & Triple AI Output** | Turnkey `docker compose` stack for individuals and civic/press/public instances featuring plain-language intake, legal/procedural navigation alongside anonymized evidence, and the **3 AI outputs**: local LLM, API / Open MCP server, and portable *Clean Case Bundle (`.md`)* export. |
| **Q4** *(Mar–May 2028)* | **Real-World Validation & Adaptation Guides** | 1–2 audited multi-tier Legal Packs (EU/Spain consumer rights, housing & local administrative procedure); real-world usability validation with everyday citizens alongside 2–3 consumer, press, or civic associations; open replication and jurisdiction-adaptation guides. |

### Explicit Non-Goals (Anti-Hype Boundary)

- **Not binding legal advice or a substitute for a lawyer:** Isonoma empowers lawful citizen self-reliance, statutory comprehension, and initial case preparation anchored to verbatim official sources; consulting a legal professional always remains an open option.
- **No Lean 4 or unattended LLM "auto-formalization"** of entire legal codes.
- **No scraping of closed or CAPTCHA-gated portals** (only open official gazettes and reusable public jurisprudence/doctrine).

---

## Related Open-Source Primitives

Isonoma builds on existing MIT/Apache-2.0 tools by [@JCarrascoF](https://github.com/JCarrascoF):

- [`antiquarIO`](https://github.com/JCarrascoF/antiquarIO) — Local PDF/VLM parser, NER anonymizer, and MCP server.
- [`baseeker`](https://github.com/JCarrascoF/baseeker) — Hybrid SQLite (`FTS5` + vector) search and reference graph engine.
- [`khora`](https://github.com/JCarrascoF/khora) — Human-centered, non-technical PWA interface patterns.
- [`path`](https://github.com/JCarrascoF/path) — Self-hosted Docker platform with MCP integration.

## License

[MIT](LICENSE)
