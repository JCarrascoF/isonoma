#!/usr/bin/env python3
"""Deterministic evaluator & golden-case test runner for Isonoma declarative workflows."""

from __future__ import annotations

import argparse
import json
import sqlite3
from pathlib import Path
from typing import Any

from pack_utils import DEFAULT_DB_PATH, FIXTURES_DIR, POC_DIR

WORKFLOW_SUITES: list[tuple[Path, Path]] = [
    (FIXTURES_DIR / "workflow_admin_claim.json", DEFAULT_DB_PATH),
    (FIXTURES_DIR / "workflow_consumo.json", POC_DIR / "sample_consumo_pack.sqlite"),
    (FIXTURES_DIR / "workflow_arrendamientos.json", POC_DIR / "sample_arrendamientos_pack.sqlite"),
    (FIXTURES_DIR / "workflow_ruido_vecinal.json", POC_DIR / "sample_convivencia_pack.sqlite"),
]


def _matches_condition(condition: dict[str, Any], facts: dict[str, Any]) -> bool:
    if condition.get("default") is True:
        return True
    return all(facts.get(k) == v for k, v in condition.items())


def evaluate_workflow(
    workflow: dict[str, Any],
    facts: dict[str, Any],
    db_path: Path | None = None,
) -> dict[str, Any]:
    """Execute the declarative state machine deterministically and resolve verbatim citations."""
    states_by_id = {s["id"]: s for s in workflow["states"]}
    current_id = workflow["initial_state"]
    visited: list[dict[str, Any]] = []
    citations_seen: list[str] = []

    max_hops = len(states_by_id) + 1
    for _ in range(max_hops):
        state = states_by_id[current_id]
        visited.append(state)
        for key in state.get("legal_basis", []):
            if key not in citations_seen:
                citations_seen.append(key)

        next_id = None
        for transition in state.get("transitions", []):
            if _matches_condition(transition["condition"], facts):
                next_id = transition["target_state"]
                break

        if next_id is None or next_id in {s["id"] for s in visited}:
            break
        current_id = next_id

    resolved_citations: dict[str, dict[str, str]] = {}
    if db_path and db_path.exists():
        conn = sqlite3.connect(db_path)
        conn.row_factory = sqlite3.Row
        try:
            for key in citations_seen:
                row = conn.execute(
                    "SELECT citation_key, title, body_text, official_url, status, content_sha256 "
                    "FROM normative_units WHERE citation_key = ?",
                    (key,),
                ).fetchone()
                if row:
                    resolved_citations[key] = dict(row)
        finally:
            conn.close()

    return {
        "path": [s["id"] for s in visited],
        "states": visited,
        "citations": citations_seen,
        "resolved_citations": resolved_citations,
    }


def run_golden_cases(workflow: dict[str, Any], db_path: Path) -> bool:
    """Run all regression golden cases and return True if all pass."""
    all_passed = True
    for case in workflow["golden_cases"]:
        result = evaluate_workflow(workflow, case["input_facts"], db_path)
        path_ok = result["path"] == case["expected_path"]
        citations_ok = all(c in result["citations"] for c in case["expected_citations"])
        db_ok = all(c in result["resolved_citations"] for c in case["expected_citations"])
        passed = path_ok and citations_ok and db_ok
        all_passed = all_passed and passed

        label = "PASS" if passed else "FAIL"
        print(f"[{label}] {case['id']}: {case['description']}")
        print(f"       path={' -> '.join(result['path'])}")
        if not passed:
            print(f"       expected_path={case['expected_path']} path_ok={path_ok}")
            print(f"       citations_ok={citations_ok} db_ok={db_ok}")
    return all_passed


def main() -> None:
    parser = argparse.ArgumentParser(description="Evaluate Isonoma declarative legal workflow.")
    parser.add_argument("--workflow", type=Path, default=None)
    parser.add_argument("--db", type=Path, default=None)
    parser.add_argument(
        "--case",
        type=str,
        default=None,
        help="Optional golden_case id to print detailed step-by-step citations.",
    )
    args = parser.parse_args()

    if args.case:
        wf_path = args.workflow or (FIXTURES_DIR / "workflow_admin_claim.json")
        db_path = args.db or DEFAULT_DB_PATH
        workflow = json.loads(wf_path.read_text(encoding="utf-8"))
        matches = [c for c in workflow["golden_cases"] if c["id"] == args.case]
        if not matches:
            raise SystemExit(f"Unknown case id: {args.case}")
        case = matches[0]
        res = evaluate_workflow(workflow, case["input_facts"], db_path)
        print(f"Case: {case['description']}")
        for step in res["states"]:
            print(f"\n== {step['title']} ==")
            print(f"   {step['plain_summary']}")
            print(f"   Deadline: {step.get('deadline_rule', 'N/A')}")
            for key in step.get("legal_basis", []):
                unit = res["resolved_citations"].get(key)
                if unit:
                    print(f"   Citation [{key}] ({unit['status']}): {unit['title']}")
        return

    suites = (
        [(args.workflow or FIXTURES_DIR / "workflow_admin_claim.json", args.db or DEFAULT_DB_PATH)]
        if (args.workflow is not None or args.db is not None)
        else WORKFLOW_SUITES
    )

    all_ok = True
    for wf_path, db_path in suites:
        workflow = json.loads(wf_path.read_text(encoding="utf-8"))
        print(f"=== {workflow['id']} ({db_path.name}) ===")
        ok = run_golden_cases(workflow, db_path)
        all_ok = all_ok and ok

    if not all_ok:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
