#!/usr/bin/env python3
"""Regulatory Drift Monitor: detect SHA-256 changes in official XML and flag affected workflow steps."""

from __future__ import annotations

import argparse
import difflib
import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pack_utils import DEFAULT_DB_PATH, FIXTURES_DIR, parse_boe_xml


def check_drift(
    db_path: Path,
    incoming_xml: Path,
    workflow_path: Path,
    apply_changes: bool = False,
) -> list[dict[str, Any]]:
    """Compare incoming official XML against stored SHA-256 hashes in SQLite."""
    if not db_path.exists():
        raise FileNotFoundError(
            f"SQLite pack not found at {db_path}. Run build_sample_pack.py first."
        )

    incoming = parse_boe_xml(incoming_xml)
    workflow = json.loads(workflow_path.read_text(encoding="utf-8"))
    now_iso = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")

    conn = sqlite3.connect(db_path)
    conn.row_factory = sqlite3.Row
    findings: list[dict[str, Any]] = []

    try:
        for unit in incoming["units"]:
            row = conn.execute(
                "SELECT id, citation_key, body_text, content_sha256, status "
                "FROM normative_units WHERE citation_key = ?",
                (unit["citation_key"],),
            ).fetchone()
            if row is None:
                continue

            old_hash = row["content_sha256"]
            new_hash = unit["content_sha256"]
            changed = old_hash != new_hash

            affected_steps = [
                state["id"]
                for state in workflow["states"]
                if unit["citation_key"] in state.get("legal_basis", [])
            ]

            diff_summary = ""
            if changed:
                diff_lines = list(
                    difflib.unified_diff(
                        row["body_text"].splitlines(),
                        unit["body_text"].splitlines(),
                        fromfile=f"{unit['citation_key']} (pack)",
                        tofile=f"{unit['citation_key']} (incoming)",
                        lineterm="",
                    )
                )
                diff_summary = "\n".join(diff_lines)

            status = "affected_by_reform" if changed else "unchanged"
            findings.append(
                {
                    "unit_id": row["id"],
                    "citation_key": unit["citation_key"],
                    "status": status,
                    "previous_sha256": old_hash,
                    "observed_sha256": new_hash,
                    "affected_workflow_steps": affected_steps if changed else [],
                    "diff_summary": diff_summary,
                }
            )

            if apply_changes:
                conn.execute(
                    """
                    INSERT INTO reform_checks (
                        unit_id, checked_at, previous_sha256, observed_sha256,
                        status, diff_summary, affected_workflow_steps
                    ) VALUES (?, ?, ?, ?, ?, ?, ?)
                    """,
                    (
                        row["id"],
                        now_iso,
                        old_hash,
                        new_hash,
                        status,
                        diff_summary,
                        json.dumps(affected_steps if changed else []),
                    ),
                )
                if changed:
                    conn.execute(
                        "UPDATE normative_units SET status = 'affected_by_reform' WHERE id = ?",
                        (row["id"],),
                    )

        if apply_changes:
            conn.commit()
    finally:
        conn.close()

    return findings


def main() -> None:
    parser = argparse.ArgumentParser(description="Check regulatory drift via SHA-256.")
    parser.add_argument("--db", type=Path, default=DEFAULT_DB_PATH)
    parser.add_argument(
        "--incoming-xml",
        type=Path,
        default=FIXTURES_DIR / "boe_ley39_2015_reformed.xml",
    )
    parser.add_argument(
        "--workflow",
        type=Path,
        default=FIXTURES_DIR / "workflow_admin_claim.json",
    )
    parser.add_argument(
        "--apply",
        action="store_true",
        help="Persist reform_checks rows and mark affected units in SQLite.",
    )
    args = parser.parse_args()

    findings = check_drift(args.db, args.incoming_xml, args.workflow, apply_changes=args.apply)
    drifted = [f for f in findings if f["status"] == "affected_by_reform"]

    print(f"Regulatory Drift Check ({len(findings)} units verified, {len(drifted)} drifted):")
    for item in findings:
        tag = "DRIFT" if item["status"] == "affected_by_reform" else "OK   "
        print(f"  [{tag}] {item['citation_key']} ({item['observed_sha256'][:12]}...)")
        if item["status"] == "affected_by_reform":
            print(f"          previous={item['previous_sha256'][:12]}...")
            print(f"          affected_workflow_steps={item['affected_workflow_steps']}")
            if item["diff_summary"]:
                for line in item["diff_summary"].splitlines()[:8]:
                    print(f"          {line}")


if __name__ == "__main__":
    main()
