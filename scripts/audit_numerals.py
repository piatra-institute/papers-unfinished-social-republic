"""Exhaustive numeral audit of paper/PAPER.md against claims.yaml. No allowlist.

Every digit sequence and every number word in the body (abstract included) is one occurrence.
Each occurrence needs one binding:
  - a computation claim whose passage contains it and whose reported value is that token
    (a trailing % is part of the token), or
  - any other claim (source, definition, assumption, interpretation) whose passage contains it.
Tokens with a decimal point or a percent sign, which look like results, must be bound by a
computation or source claim, or declared by a definition or assumption claim (a threshold or a
model input); an interpretation claim never binds them. Headings count as labels; the front matter is skipped.
Unbound occurrences are listed and the script exits 1.

Run from the repository root:  uv run --with pyyaml python scripts/audit_numerals.py
"""
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
text = (ROOT / "paper" / "PAPER.md").read_text(encoding="utf-8")
claims = yaml.safe_load((ROOT / "claims.yaml").read_text(encoding="utf-8"))["claims"]

WORDS = ("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen "
         "sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred "
         "thousand million billion trillion first second third fourth fifth sixth seventh eighth ninth tenth "
         "once twice half halves quarter quarters single double triple dozen").split()
NUM = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?%?|\b(?:" + "|".join(WORDS) + r")\b", re.I)


def norm(s: str) -> str:
    return re.sub(r"\s+", " ", s).strip()


lines = text.split("\n")
fm_end = [i for i, l in enumerate(lines) if l.strip() == "---"][1]
body_start = fm_end + 1
refs = next((i for i, l in enumerate(lines) if l.startswith("## References")), len(lines))

passages = [(norm(c["passage"]), c) for c in claims]
report = {"label": 0, "computation": 0, "source": 0, "other": 0}
unbound = []
for li in range(body_start, refs):
    line = lines[li]
    if not line.strip():
        continue
    if line.startswith("#"):
        report["label"] += len(NUM.findall(line))
        continue
    nline = norm(line)
    spans = []
    for p, c in passages:
        s = nline.find(p)
        while s != -1:
            spans.append((s, s + len(p), c))
            s = nline.find(p, s + 1)
    for m in NUM.finditer(nline):
        tok = m.group(0)
        cover = [c for s, e, c in spans if s <= m.start() and m.end() <= e]
        comp = [c for c in cover if c["kind"] == "computation" and str(c["evidence"]["reported"]) == tok]
        src = [c for c in cover if c["kind"] == "source"]
        other = [c for c in cover if c["kind"] not in ("computation", "source")]
        resultlike = "." in tok or tok.endswith("%")
        if comp:
            report["computation"] += 1
        elif src:
            report["source"] += 1
        elif other and not resultlike:
            report["other"] += 1
        elif [c for c in other if c["kind"] in ("definition", "assumption")]:
            report["other"] += 1
        else:
            unbound.append((li + 1, tok, nline[max(0, m.start() - 50):m.end() + 25]))

print(report)
print("unbound:", len(unbound))
for u in unbound:
    print(u)
sys.exit(1 if unbound else 0)
