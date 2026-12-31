"""Render argument_contract.md from argument_contract.json (same folder)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
c = json.loads((HERE / "argument_contract.json").read_text(encoding="utf-8"))
s, src, doc, g = c["synthesis"], c["source"], c["document"], c["gate"]
ev = {e["claim_id"]: e for e in s["evidence_map"]}
o = ["# Argument contract", "", "## 1. Source-bound identity", "",
     f"- Contract ID · `{c['contract_id']}`", f"- Artifact · `{src['reviewed_artifact']}` (tag `{src['git_tag']}`) · SHA-256 `{src['sha256']}`",
     f"- PDF · SHA-256 `{src['pdf']['sha256']}`", "- L = line of the Rmd. p. = PDF page.", "",
     "## 2. Document profile", "", f"{doc['title']} · {doc['language']} · {doc['page_count']} pages · {doc['word_count']} words in source · profile {c['profile']}", "",
     "|ID|Section|Locator|Reader|Function|", "|---|---|---|---|---|"]
o += [f"|{x['section_id']}|{x['title']}|{x['locator']}|{x['reader_id']}|{x['function']}|" for x in c["section_map"]]
o += ["", "## 3. Thesis, question, and contribution", "", f"**Thesis.** {s['thesis']}", "", f"**Question.** {s['research_question']}", "",
      f"**Contribution.** {s['contribution']}", "", f"**Claim type.** {s['claim_type']}", "", "## 4. Core claims", ""]
o += [f"- **{x['claim_id']}** {x['text']} *({x['strength']})*" for x in s["core_claims"]]
o += ["", "## 5. Claim → evidence → scope map", "", "|Claim|Locator|Evidence|Scope|", "|---|---|---|---|"]
o += [f"|{k}|{e['source_locator']}|{e['evidence']}|{e['scope']}|" for k, e in ev.items()]
o += ["", "**Scope conditions**", ""] + [f"- {x}" for x in s["scope_conditions"]]
o += ["", "## 6. Profile-specific contract", ""]
for k, v in s["profile_fields"].items():
    o += [f"**{k}**", ""] + ([f"- {x}" for x in v] if isinstance(v, list) else [v]) + [""]
o += ["## 7. What the document does not claim", ""] + [f"- {x}" for x in s["non_claims"]]
o += [f"- [{x['section_id']}] {n}" for x in c["section_map"] for n in x["non_claims"]]
o += ["", "## 8. Terminology", "", "|Use|Avoid|Reason|", "|---|---|---|"]
o += [f"|{t['preferred']}|{', '.join(t['avoid'])}|{t['reason']}|" for t in s["terminology"]]
o += ["", "## 9. Reconciliation log", ""]
for q, a in zip(c["reconciliation"]["questions"], c["reconciliation"]["responses"]):
    o += [f"- **{q}** {a}"]
o += ["", "Wording left open by the text", ""] + [f"- [{x['section_id']}] {n}" for x in c["section_map"] for n in x["ambiguities"]]
o += ["", "## 10. Gate verdict", "", f"**{g['status']}** · round {g['round']} · {g['checked_at']}", ""] + [f"- {x}" for x in g["reasons"]]
(HERE / "argument_contract.md").write_text("\n".join(o) + "\n", encoding="utf-8")
