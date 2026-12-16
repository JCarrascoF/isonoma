-- Isonoma Open Legal Graph Pack — SQLite Schema v0.1 (Seed PoC)
-- Portable, auditable, versioned regulatory knowledge graph + FTS5 hybrid index.

PRAGMA foreign_keys = ON;

-- Pack-level metadata (versioning, provenance, build timestamp)
CREATE TABLE IF NOT EXISTS pack_metadata (
    key TEXT PRIMARY KEY,
    value TEXT NOT NULL
);

-- Official legal sources (EU directives, national laws, municipal ordinances, open doctrine)
CREATE TABLE IF NOT EXISTS sources (
    id TEXT PRIMARY KEY,
    title TEXT NOT NULL,
    jurisdiction_level TEXT NOT NULL CHECK (
        jurisdiction_level IN ('eu', 'state', 'regional', 'municipal', 'doctrine')
    ),
    jurisdiction_code TEXT NOT NULL, -- e.g. 'ES', 'ES-MD-MADRID', 'EU'
    official_uri TEXT NOT NULL,      -- ELI, BOE ID URL, municipal gazette URL, or doctrine URL
    source_format TEXT NOT NULL CHECK (
        source_format IN ('xml_boe', 'xml_akoma', 'xml_eurlex', 'pdf_assisted', 'doctrine_open')
    ),
    published_at TEXT,               -- ISO-8601 date (YYYY-MM-DD)
    fetched_at TEXT NOT NULL,        -- ISO-8601 UTC timestamp
    content_sha256 TEXT NOT NULL
);

-- Literal normative units (articles, sections, ordinance clauses, doctrine holdings)
CREATE TABLE IF NOT EXISTS normative_units (
    id TEXT PRIMARY KEY,
    source_id TEXT NOT NULL REFERENCES sources(id) ON DELETE CASCADE,
    citation_key TEXT NOT NULL UNIQUE, -- e.g. 'BOE-A-2015-10565#a24'
    title TEXT NOT NULL,
    article_number TEXT,
    body_text TEXT NOT NULL,           -- Verbatim official text (never paraphrased)
    effective_from TEXT,               -- ISO-8601 date
    effective_until TEXT,              -- NULL if currently in force
    status TEXT NOT NULL DEFAULT 'active' CHECK (
        status IN ('active', 'amended', 'repealed', 'affected_by_reform')
    ),
    official_url TEXT NOT NULL,
    content_sha256 TEXT NOT NULL,
    open_textured_terms TEXT NOT NULL DEFAULT '[]' -- JSON array of indeterminate legal terms
);

CREATE INDEX IF NOT EXISTS idx_normative_units_source
    ON normative_units(source_id);

CREATE INDEX IF NOT EXISTS idx_normative_units_status
    ON normative_units(status);

-- Full-text search index (BM25) over verbatim normative units
CREATE VIRTUAL TABLE IF NOT EXISTS normative_fts USING fts5(
    unit_id UNINDEXED,
    citation_key,
    title,
    body_text,
    tokenize = 'unicode61 remove_diacritics 2'
);

-- Typed directed edges between normative units
CREATE TABLE IF NOT EXISTS edges (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    from_unit_id TEXT NOT NULL REFERENCES normative_units(id) ON DELETE CASCADE,
    to_unit_id TEXT NOT NULL REFERENCES normative_units(id) ON DELETE CASCADE,
    relation_type TEXT NOT NULL CHECK (
        relation_type IN ('amends', 'repeals', 'supersedes', 'implements', 'cites', 'interprets')
    ),
    evidence_excerpt TEXT,
    confidence TEXT NOT NULL DEFAULT 'deterministic' CHECK (
        confidence IN ('deterministic', 'assisted_audited')
    ),
    created_at TEXT NOT NULL,
    UNIQUE(from_unit_id, to_unit_id, relation_type)
);

CREATE INDEX IF NOT EXISTS idx_edges_from ON edges(from_unit_id);
CREATE INDEX IF NOT EXISTS idx_edges_to ON edges(to_unit_id);

-- Regulatory Drift Monitor log (SHA-256 verification against official gazette updates)
CREATE TABLE IF NOT EXISTS reform_checks (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    unit_id TEXT NOT NULL REFERENCES normative_units(id) ON DELETE CASCADE,
    checked_at TEXT NOT NULL,
    previous_sha256 TEXT NOT NULL,
    observed_sha256 TEXT NOT NULL,
    status TEXT NOT NULL CHECK (status IN ('unchanged', 'affected_by_reform')),
    diff_summary TEXT,
    affected_workflow_steps TEXT NOT NULL DEFAULT '[]' -- JSON array of workflow state IDs
);

CREATE INDEX IF NOT EXISTS idx_reform_checks_unit ON reform_checks(unit_id);
