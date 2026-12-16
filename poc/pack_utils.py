"""Shared helpers for Isonoma Seed PoC scripts (stdlib only)."""

from __future__ import annotations

import hashlib
import re
import xml.etree.ElementTree as ET
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
SPEC_DIR = REPO_ROOT / "spec"
POC_DIR = REPO_ROOT / "poc"
FIXTURES_DIR = POC_DIR / "fixtures"
DEFAULT_DB_PATH = POC_DIR / "sample_admin_pack.sqlite"


def sha256_text(text: str) -> str:
    """Return canonical SHA-256 hex digest for normalized text."""
    normalized = re.sub(r"\s+", " ", text.strip())
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def parse_boe_xml(xml_path: Path) -> dict[str, Any]:
    """Deterministically parse a BOE Consolidado XML extract into source + units."""
    tree = ET.parse(xml_path)
    root = tree.getroot()

    meta = root.find("metadatos")
    if meta is None:
        raise ValueError(f"Missing <metadatos> in {xml_path}")

    boe_id = (meta.findtext("identificador") or "").strip()
    title = (meta.findtext("titulo") or "").strip()
    published_at = (meta.findtext("fecha_publicacion") or "").strip()
    official_uri = (meta.findtext("url_eli") or "").strip()

    units: list[dict[str, Any]] = []
    for bloque in root.findall("./texto/bloque"):
        bloque_id = bloque.attrib.get("id", "").strip()
        unit_title = bloque.attrib.get("titulo", "").strip()
        effective_from = bloque.attrib.get("fecha_vigencia", "").strip()
        paragraphs = [
            "".join(p.itertext()).strip()
            for p in bloque.findall("p")
            if "".join(p.itertext()).strip()
        ]
        body_text = "\n".join(paragraphs)
        article_num = bloque_id.lstrip("a") if bloque_id.startswith("a") else bloque_id
        citation_key = f"{boe_id}#{bloque_id}"
        units.append(
            {
                "id": f"boe_{boe_id}_{bloque_id}".lower().replace("-", "_"),
                "source_id": boe_id,
                "citation_key": citation_key,
                "title": unit_title,
                "article_number": article_num,
                "body_text": body_text,
                "effective_from": effective_from or published_at,
                "official_url": f"{official_uri}#{bloque_id}",
                "content_sha256": sha256_text(body_text),
                "open_textured_terms": [],
            }
        )

    raw_xml = xml_path.read_text(encoding="utf-8")
    return {
        "source": {
            "id": boe_id,
            "title": title,
            "jurisdiction_level": "state",
            "jurisdiction_code": "ES",
            "official_uri": official_uri,
            "source_format": "xml_boe",
            "published_at": published_at,
            "content_sha256": sha256_text(raw_xml),
        },
        "units": units,
    }
