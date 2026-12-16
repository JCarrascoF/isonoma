#!/usr/bin/env python3
"""Regression test: check_drift --apply persists reform_checks and flags affected units."""

from __future__ import annotations

import shutil
import sqlite3
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

from check_drift import check_drift
from pack_utils import DEFAULT_DB_PATH, FIXTURES_DIR


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        db_copy = Path(tmp) / "pack.sqlite"
        shutil.copyfile(DEFAULT_DB_PATH, db_copy)

        findings = check_drift(
            db_copy,
            FIXTURES_DIR / "boe_ley39_2015_reformed.xml",
            FIXTURES_DIR / "workflow_admin_claim.json",
            apply_changes=True,
        )

        drifted = [f for f in findings if f["status"] == "affected_by_reform"]
        assert len(findings) == 7, f"expected 7 verified units, got {len(findings)}"
        assert [f["citation_key"] for f in drifted] == ["BOE-A-2015-10565#a24"], drifted

        conn = sqlite3.connect(db_copy)
        try:
            checks = conn.execute("SELECT COUNT(*) FROM reform_checks").fetchone()[0]
            assert checks == 7, f"expected 7 reform_checks rows, got {checks}"

            status = conn.execute(
                "SELECT status FROM normative_units WHERE citation_key = ?",
                ("BOE-A-2015-10565#a24",),
            ).fetchone()[0]
            assert status == "affected_by_reform", status

            untouched = conn.execute(
                "SELECT status FROM normative_units WHERE citation_key = ?",
                ("BOE-A-2015-10565#a21",),
            ).fetchone()[0]
            assert untouched == "active", untouched
        finally:
            conn.close()

    print("[PASS] check_drift --apply: reform_checks persisted, affected unit flagged, others untouched")


if __name__ == "__main__":
    main()
