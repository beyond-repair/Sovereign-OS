"""Docs-existence and claim-cap gate for Sovereign-OS RESEARCH tree.

Does not validate product behavior. Absence of control_plane service code,
agent runtime, or knowledge graphs is expected at claim level 0.
"""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

REQUIRED = [
    "README.md",
    "RESEARCH.md",
    "LICENSE",
    "SECURITY.md",
    "GOVERNANCE.md",
    "CONSTITUTION.md",
    "docs/architecture.md",
    "docs/evidence-package.md",
    "docs/mvs-roadmap.md",
    "schemas/evidence_package.json",
]

FORBIDDEN_UNCAPED = [
    "fully autonomous",
    "production control plane",
    "live refusal engine",
    "deployed capital kernel",
]


def test_required_docs_exist():
    missing = [p for p in REQUIRED if not (ROOT / p).is_file()]
    assert missing == [], f"missing required docs: {missing}"


def test_readme_states_research():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    assert "RESEARCH" in text
    for phrase in FORBIDDEN_UNCAPED:
        assert phrase not in text, f"uncapped product phrase present: {phrase}"


def test_research_md_claim_zero():
    text = (ROOT / "RESEARCH.md").read_text(encoding="utf-8")
    assert "Claim level" in text or "claim level" in text
    assert "0" in text
    assert "RESEARCH" in text


def test_constitution_invariants_present():
    text = (ROOT / "CONSTITUTION.md").read_text(encoding="utf-8")
    assert "INV-001" in text
    assert "INV-002" in text
    assert "Refusal is the default" in text or "refusal" in text.lower()


def test_schema_is_valid_json():
    import json
    schema = json.loads((ROOT / "schemas/evidence_package.json").read_text(encoding="utf-8"))
    assert schema.get("title") == "SovereignOS Evidence Package"
    assert "required" in schema
