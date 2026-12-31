"""Merge the editor's decisions with the verbatim findings and write adjudication.json and adjudication.md.

Reads adjudication_decisions.json (statuses, evidence, reasoning) and the findings tables of the
three reports. Verifies that every finding in the tables has exactly one decision. Standard library only.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
PROJECT = HERE.parents[2]
CONTRACT_DIR = PROJECT / "quality_reports/argument_contracts/ia_diffusion/297e9d0addda"
ARTIFACT = CONTRACT_DIR / "ia_diffusion.Rmd"
CONTRACT = CONTRACT_DIR / "argument_contract.json"
SOURCES = {
    "R1": HERE / "design.md",
    "R2": HERE / "technical-writing.md",
    "R3": HERE / "exposition.md",
    "R4": CONTRACT_DIR / "section_reads/section_S01_framing.md",
    "R5": CONTRACT_DIR / "section_reads/section_S05_equilibrium_sets.md",
}
PREFIX = {"D": "R1", "T": "R2", "X": "R3"}


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rel(path: Path) -> str:
    return str(path.relative_to(PROJECT))


def table_findings(path: Path, prefix: str) -> dict[str, dict[str, str]]:
    """Rows of the form | ID | severity | location | criticism | evidence | fix |."""
    rows: dict[str, dict[str, str]] = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith(f"| {prefix}-"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split(" | ")]
        if len(cells) != 6:
            raise ValueError(f"unexpected row in {path.name}: {line[:60]}")
        if cells[0] in rows:
            raise ValueError(f"repeated finding {cells[0]} in {path.name}")
        rows[cells[0]] = {"severity": cells[1], "quote": cells[3]}
    return rows


def bullets(items: list[str]) -> list[str]:
    return [f"  - {item}" for item in items] or ["  - none"]


def main() -> None:
    decisions = json.loads((HERE / "adjudication_decisions.json").read_text(encoding="utf-8"))
    tables: dict[str, dict[str, str]] = {}
    for prefix, source in PREFIX.items():
        tables |= table_findings(SOURCES[source], prefix)
    ids = [d["id"] for d in decisions]
    from_reports = {i for i in ids if i.split("-")[0] in PREFIX}
    if len(ids) != len(set(ids)):
        raise ValueError(f"repeated decisions: {[i for i, k in Counter(ids).items() if k > 1]}")
    if from_reports != set(tables):
        raise ValueError(f"decisions and reports disagree: {from_reports ^ set(tables)}")

    findings = []
    for d in decisions:
        row = tables.get(d["id"], {})
        findings.append({
            "finding_id": d["id"],
            "source_review": d.get("src") or PREFIX[d["id"].split("-")[0]],
            "quoted_finding": row.get("quote") or d["quote"],
            "type": d["type"],
            "severity": row.get("severity") or d["severity"],
            "scientific_dimension": d["dim"],
            "held_decision": d.get("held", False),
            "status": d["status"],
            "source_locations": d["loc"],
            "defect_evidence": d.get("defect", []),
            "refuting_evidence": d.get("refute", []),
            "mechanical_checks": d.get("checks", []),
            "reasoning": d["why"],
            "proposed_fix_assessment": d["fix"],
            "disposition": d["disp"],
        })

    count = Counter(f["status"] for f in findings)
    summary = {
        "total": len(findings), "confirmed": count["CONFIRMED"], "partial": count["PARTIAL"],
        "refuted": count["REFUTED"], "unresolved": count["UNRESOLVED"],
        "held_decisions": sum(f["held_decision"] for f in findings),
    }
    if count["UNRESOLVED"]:
        raise ValueError("unresolved findings need a BLOCKED verdict written by hand")
    contract = json.loads(CONTRACT.read_text(encoding="utf-8"))
    artifact_hash = sha256(ARTIFACT)
    intact = artifact_hash == contract["source"]["sha256"] == sha256(PROJECT / "ia_diffusion.Rmd")
    if contract["gate"]["status"] != "PASS":
        raise ValueError("the argument contract has not passed its gate")
    if not intact:
        raise ValueError("manuscript, frozen copy and contract do not share one hash")
    record = {
        "schema_version": "1.0",
        "adjudication_id": "ia_diffusion:297e9d0addda:round1",
        "source": {"reviewed_artifact": rel(ARTIFACT), "sha256": artifact_hash, "artifact_intact": intact},
        "contract": {
            "required": True, "path": rel(CONTRACT), "sha256": sha256(CONTRACT),
            "contract_id": contract["contract_id"], "artifact_sha256": contract["source"]["sha256"],
            "status": contract["gate"]["status"], "stale": False,
        },
        "review_sources": [{"review_id": k, "path": rel(p), "sha256": sha256(p)} for k, p in SOURCES.items()],
        "findings": findings,
        "summary": summary,
        "adjudication": {
            "verdict": "READY_FOR_IMPLEMENTATION",
            "checked_at": datetime.now().astimezone().isoformat(timespec="seconds"),
            "reasons": [
                "The artifact and the contract share the hash of the live manuscript.",
                "Confirmed and partial findings exist and none is unresolved.",
                "Findings marked owner_decision or needs_design are not forwarded as corrections.",
            ],
        },
    }
    (HERE / "adjudication.json").write_text(json.dumps(record, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")

    c = record["contract"]
    out = [
        "# Adjudication of the three reports on AI Diffusion (ia-diffusion-v2.1)", "",
        "## 1. Source and contract", "",
        f"- Artifact: `{record['source']['reviewed_artifact']}`, SHA-256 `{artifact_hash}`, identical to the live manuscript",
        f"- Contract: `{c['contract_id']}`, status {c['status']}, SHA-256 `{c['sha256']}`",
        *[f"- {s['review_id']}: `{s['path']}`, SHA-256 `{s['sha256']}`" for s in record["review_sources"]], "",
        "## 2. Executive disposition", "",
        f"{summary['total']} findings: {summary['confirmed']} confirmed, {summary['partial']} partial, "
        f"{summary['refuted']} refuted, {summary['unresolved']} unresolved. "
        f"{summary['held_decisions']} touch a decision already recorded by the author.", "",
        "Severity is the reviewer's. Where I lower it, the reasoning says so. D-06 and X-07, D-08 and X-03, X-08 and T-08, "
        "X-11 and T-04, X-12 and T-05, X-04 and T-16, X-06 and T-02, X-17 and T-06, D-14 and T-21 describe overlapping problems from two dimensions. "
        "E-01 to E-03 come from the section reads behind the contract, in the editor's wording.", "",
        "## 3. Findings", "", "| ID | Severity | Status | Held | Proposed fix | Finding |", "|---|---|---|---|---|---|",
        *[f"| {f['finding_id']} | {f['severity']} | {f['status']} | {'yes' if f['held_decision'] else 'no'} | "
          f"{f['proposed_fix_assessment']} | {f['quoted_finding']} |" for f in findings], "",
        "## 4. Evidence and reasoning", "",
    ]
    for f in findings:
        out += [f"### {f['finding_id']} · {f['status']} · {f['severity']}", "", f"> {f['quoted_finding']}", "",
                f"- Location: {', '.join(f['source_locations'])}", "- Evidence of the defect:", *bullets(f["defect_evidence"]),
                "- Evidence against:", *bullets(f["refuting_evidence"]), "- Checks:", *bullets(f["mechanical_checks"]),
                f"- Reasoning: {f['reasoning']}", f"- Disposition ({f['proposed_fix_assessment']}): {f['disposition']}", ""]

    def listed(key: str, value: object) -> str:
        return ", ".join(f["finding_id"] for f in findings if f[key] == value) or "none"

    out += ["## 5. Owner decisions and fixes that need design", "",
            f"- Touch a recorded decision: {listed('held_decision', True)}",
            f"- Belong to the author: {listed('proposed_fix_assessment', 'owner_decision')}",
            f"- Need design work before any edit: {listed('proposed_fix_assessment', 'needs_design')}",
            f"- Unsafe as proposed: {listed('proposed_fix_assessment', 'unsafe')}", "",
            "## 6. Unresolved items", "", f"{listed('status', 'UNRESOLVED').capitalize()}.", "",
            "## 7. Verdict", "", f"**{record['adjudication']['verdict']}**, checked at {record['adjudication']['checked_at']}.", "",
            *[f"- {reason}" for reason in record["adjudication"]["reasons"]], "",
            "The verdict is technical. The author asked for a report, so no edit to the manuscript is authorized by it."]
    (HERE / "adjudication.md").write_text("\n".join(out) + "\n", encoding="utf-8")
    print(json.dumps(summary))


if __name__ == "__main__":
    main()
