#!/usr/bin/env python3
"""Compile an Open Legal Graph Pack (.sqlite) from BOE XML, municipal ordinance, and open doctrine."""

from __future__ import annotations

import argparse
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from check_drift import check_drift
from pack_utils import (
    DEFAULT_DB_PATH,
    FIXTURES_DIR,
    SPEC_DIR,
    parse_boe_xml,
    sha256_text,
)

VIEWER_PATH = Path(__file__).resolve().parent.parent / "docs" / "index.html"
_MARKER_START = "// __PACK_DATA_START__"
_MARKER_END = "// __PACK_DATA_END__"


def _insert_source(conn: sqlite3.Connection, src: dict[str, Any], fetched_at: str) -> None:
    conn.execute(
        """
        INSERT INTO sources (
            id, title, jurisdiction_level, jurisdiction_code,
            official_uri, source_format, published_at, fetched_at, content_sha256
        ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
        """,
        (
            src["id"],
            src["title"],
            src["jurisdiction_level"],
            src["jurisdiction_code"],
            src["official_uri"],
            src["source_format"],
            src.get("published_at"),
            fetched_at,
            src["content_sha256"],
        ),
    )


def _insert_unit(conn: sqlite3.Connection, unit: dict[str, Any]) -> None:
    conn.execute(
        """
        INSERT INTO normative_units (
            id, source_id, citation_key, title, article_number,
            body_text, effective_from, effective_until, status,
            official_url, content_sha256, open_textured_terms
        ) VALUES (?, ?, ?, ?, ?, ?, ?, NULL, 'active', ?, ?, ?)
        """,
        (
            unit["id"],
            unit["source_id"],
            unit["citation_key"],
            unit["title"],
            unit.get("article_number"),
            unit["body_text"],
            unit.get("effective_from"),
            unit["official_url"],
            unit["content_sha256"],
            json.dumps(unit.get("open_textured_terms", []), ensure_ascii=False),
        ),
    )
    conn.execute(
        """
        INSERT INTO normative_fts (unit_id, citation_key, title, body_text)
        VALUES (?, ?, ?, ?)
        """,
        (unit["id"], unit["citation_key"], unit["title"], unit["body_text"]),
    )


def _load_json_bundle(path: Path) -> tuple[dict[str, Any], list[dict[str, Any]], list[dict[str, Any]]]:
    data = json.loads(path.read_text(encoding="utf-8"))
    src = dict(data["source"])
    src["content_sha256"] = sha256_text(path.read_text(encoding="utf-8"))

    units: list[dict[str, Any]] = []
    pending_edges: list[dict[str, Any]] = []
    for raw_unit in data["units"]:
        unit = {
            "id": raw_unit["id"],
            "source_id": src["id"],
            "citation_key": raw_unit["citation_key"],
            "title": raw_unit["title"],
            "article_number": raw_unit.get("article_number"),
            "body_text": raw_unit["body_text"],
            "effective_from": raw_unit.get("effective_from"),
            "official_url": raw_unit["official_url"],
            "content_sha256": sha256_text(raw_unit["body_text"]),
            "open_textured_terms": raw_unit.get("open_textured_terms", []),
        }
        units.append(unit)
        for edge in raw_unit.get("edges", []):
            pending_edges.append(
                {
                    "from_citation_key": raw_unit["citation_key"],
                    "to_citation_key": edge["to_citation_key"],
                    "relation_type": edge["relation_type"],
                    "evidence_excerpt": edge.get("evidence_excerpt"),
                    "confidence": edge.get("confidence", "assisted_audited"),
                }
            )
    return src, units, pending_edges


def build_pack(db_path: Path) -> dict[str, int]:
    """Build sample_admin_pack.sqlite from fixtures and return summary counts."""
    if db_path.exists():
        db_path.unlink()

    schema_sql = (SPEC_DIR / "pack_schema.sql").read_text(encoding="utf-8")
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    conn = sqlite3.connect(db_path)
    try:
        conn.executescript(schema_sql)

        conn.executemany(
            "INSERT INTO pack_metadata (key, value) VALUES (?, ?)",
            [
                ("pack_id", "es-md-madrid-admin-poc"),
                ("schema_version", "0.1.0"),
                ("built_at", now_iso),
                ("description", "Seed PoC: BOE Ley 39/2015 + Madrid Ordinance + Open Doctrine"),
            ],
        )

        # 1. Deterministic BOE Consolidado XML ingestion
        boe_bundle = parse_boe_xml(FIXTURES_DIR / "boe_ley39_2015_extract.xml")
        _insert_source(conn, boe_bundle["source"], now_iso)
        for unit in boe_bundle["units"]:
            _insert_unit(conn, unit)

        # Deterministic intra-statute edges extracted from explicit BOE cross-references
        deterministic_edges = [
            (
                "BOE-A-2015-10565#a24",
                "BOE-A-2015-10565#a21",
                "cites",
                "el vencimiento del plazo máximo sin haberse notificado resolución expresa",
                "deterministic",
            ),
            (
                "BOE-A-2015-10565#a121",
                "BOE-A-2015-10565#a112",
                "cites",
                "Las resoluciones y actos a que se refiere el artículo 112.1",
                "deterministic",
            ),
            (
                "BOE-A-2015-10565#a122",
                "BOE-A-2015-10565#a24",
                "cites",
                "salvo en el supuesto previsto en el artículo 24.1, tercer párrafo",
                "deterministic",
            ),
        ]

        # 2. Assisted/audited municipal ordinance + open doctrine
        pending_edges: list[dict[str, Any]] = []
        for fname in ("municipal_ordinance_extract.json", "open_doctrine_ombudsman.json"):
            src, units, edges = _load_json_bundle(FIXTURES_DIR / fname)
            _insert_source(conn, src, now_iso)
            for unit in units:
                _insert_unit(conn, unit)
            pending_edges.extend(edges)

        # Resolve citation_keys -> unit IDs
        key_to_id = dict(
            conn.execute("SELECT citation_key, id FROM normative_units").fetchall()
        )

        pending_edge_rows = [
            (
                edge["from_citation_key"],
                edge["to_citation_key"],
                edge["relation_type"],
                edge.get("evidence_excerpt"),
                edge["confidence"],
            )
            for edge in pending_edges
        ]

        for from_key, to_key, rel, excerpt, conf in [*deterministic_edges, *pending_edge_rows]:
            conn.execute(
                """
                INSERT INTO edges (
                    from_unit_id, to_unit_id, relation_type,
                    evidence_excerpt, confidence, created_at
                ) VALUES (?, ?, ?, ?, ?, ?)
                """,
                (key_to_id[from_key], key_to_id[to_key], rel, excerpt, conf, now_iso),
            )

        conn.commit()

        counts = {
            "sources": conn.execute("SELECT COUNT(*) FROM sources").fetchone()[0],
            "normative_units": conn.execute("SELECT COUNT(*) FROM normative_units").fetchone()[0],
            "edges": conn.execute("SELECT COUNT(*) FROM edges").fetchone()[0],
        }
        return counts
    finally:
        conn.close()


def _js(value: str) -> str:
    return json.dumps(value, ensure_ascii=False)


def _viewer_block(db_path: Path) -> str:
    """Render the UNITS/EDGES JS block from the built pack plus reform drift."""
    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    try:
        units = conn.execute(
            """
            SELECT nu.citation_key, s.jurisdiction_level AS tier, nu.title,
                   nu.body_text, nu.official_url, nu.content_sha256
            FROM normative_units nu
            JOIN sources s ON nu.source_id = s.id
            ORDER BY nu.rowid
            """
        ).fetchall()
        edges = conn.execute(
            """
            SELECT fu.citation_key AS from_key, tu.citation_key AS to_key,
                   e.relation_type, e.confidence
            FROM edges e
            JOIN normative_units fu ON fu.id = e.from_unit_id
            JOIN normative_units tu ON tu.id = e.to_unit_id
            ORDER BY (e.confidence = 'deterministic'), e.rowid
            """
        ).fetchall()
    finally:
        conn.close()

    findings = {
        f["citation_key"]: f
        for f in check_drift(
            db_path,
            FIXTURES_DIR / "boe_ley39_2015_reformed.xml",
            FIXTURES_DIR / "workflow_admin_claim.json",
        )
        if f["status"] == "affected_by_reform"
    }

    unit_lines = []
    for i, u in enumerate(units):
        fields = [
            f"citation_key: {_js(u['citation_key'])}",
            f"tier: {_js(u['tier'])}",
            f"title: {_js(u['title'])}",
            f"body: {_js(u['body_text'])}",
            f"url: {_js(u['official_url'])}",
            f"sha256: {_js(u['content_sha256'])}",
        ]
        finding = findings.get(u["citation_key"])
        if finding:
            changed = [
                line
                for line in finding["diff_summary"].splitlines()
                if line[:1] in ("-", "+") and not line.startswith(("---", "+++"))
            ]
            fields.append(f"drifted_sha256: {_js(finding['observed_sha256'])}")
            fields.append(f"diff: {_js(chr(10).join(changed))}")
        suffix = "," if i < len(units) - 1 else ""
        unit_lines.append("      {\n        " + ",\n        ".join(fields) + "\n      }" + suffix)

    edge_lines = []
    for i, e in enumerate(edges):
        line = (
            f"      {{ from: {_js(e['from_key'])}, to: {_js(e['to_key'])}, "
            f'rel: {_js(e["relation_type"])}, conf: {_js(e["confidence"])} }}'
        )
        edge_lines.append(line + ("," if i < len(edges) - 1 else ""))

    return "\n".join(
        [
            f"    {_MARKER_START} generated by poc/build_sample_pack.py - do not edit by hand",
            "    const UNITS = [",
            *unit_lines,
            "    ];",
            "",
            "    const EDGES = [",
            *edge_lines,
            "    ];",
            f"    {_MARKER_END}",
        ]
    )


def _sync_viewer(db_path: Path) -> None:
    """Replace the marker-delimited data block in docs/index.html."""
    text = VIEWER_PATH.read_text(encoding="utf-8")
    start = text.rfind("\n", 0, text.index(_MARKER_START)) + 1
    end = text.find("\n", text.index(_MARKER_END) + len(_MARKER_END))
    VIEWER_PATH.write_text(text[:start] + _viewer_block(db_path) + text[end:], encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Build sample_admin_pack.sqlite.")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_DB_PATH,
        help=f"Output SQLite path (default: {DEFAULT_DB_PATH})",
    )
    args = parser.parse_args()

    counts = build_pack(args.output)
    _sync_viewer(args.output)
    print(f"Built Open Legal Graph Pack: {args.output}")
    print(
        f"  sources={counts['sources']}  "
        f"normative_units={counts['normative_units']}  "
        f"edges={counts['edges']}"
    )
    print("Synced viewer data block: docs/index.html")


if __name__ == "__main__":
    main()
