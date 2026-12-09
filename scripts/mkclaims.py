"""Generate claims.yaml from paper/PAPER.md, simulation/output/results.json and the spec below.

Run from the repository root:  uv run --with pyyaml python scripts/mkclaims.py
Every computation claim asserts that the reported token, formatted from results.json with the
stated scale and decimals, occurs in its passage. Source claims stay verified: false.
"""
import json
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
# Non-breaking spaces count as spaces, as in the checker's whitespace normalisation.
LINES = (ROOT / "paper" / "PAPER.md").read_text(encoding="utf-8").replace("\u00a0", " ").split("\n")
PARAS = [l for l in LINES if l.strip() and not l.startswith("#") and not l.startswith("---")]
RES = json.loads((ROOT / "simulation" / "output" / "results.json").read_text(encoding="utf-8"))
FILE = "simulation/output/results.json"
RUN = "main"
claims = []


def para(prefix):
    hits = [p for p in PARAS if p.startswith(prefix)]
    assert len(hits) == 1, (prefix, len(hits))
    return hits[0]


def sub(prefix, start, end=None):
    p = para(prefix)
    i = p.index(start)
    if end is None:
        return p[i:]
    j = p.index(end, i) + len(end)
    return p[i:j]


def get(ptr):
    v = RES
    for k in ptr.strip("/").split("/"):
        v = v[int(k)] if isinstance(v, list) else v[k]
    if isinstance(v, dict) and "value" in v:
        v = v["value"]
    return v


def fmt(v, scale, decimals, pct, grouped=False):
    d = (Decimal(str(v)) * Decimal(str(scale))).quantize(Decimal(1).scaleb(-decimals), rounding=ROUND_HALF_UP)
    s = f"{d:,}" if grouped else f"{d}"
    return s + ("%" if pct else "")


def add(cid, kind, passage, **kw):
    assert passage in "\n".join(PARAS), (cid, passage[:60])
    c = {"id": cid, "kind": kind, "passage": passage}
    c.update(kw)
    claims.append(c)


def raw(ptr):
    v = RES
    for k in ptr.strip("/").split("/"):
        v = v[int(k)] if isinstance(v, list) else v[k]
    return v


def comp(cid, passage, ptr, units, conditions, scale=1, decimals=0, pct=False, grouped=False, reported=None):
    if isinstance(raw(ptr), dict) and "value" in raw(ptr):
        ptr = ptr + "/value"
        conditions = conditions + f"; exact value {raw(ptr[:-6])['exact']}"
    v = get(ptr)
    rep = fmt(v, scale, decimals, pct, grouped)
    if reported is not None:
        assert rep == reported, (cid, rep, reported)
    assert rep in passage, (cid, rep)
    add(cid, "computation", passage, evidence={"file": FILE, "run_id": RUN, "pointer": ptr, "reported": rep,
        "scale": scale, "decimals": decimals, "units": units, "conditions": conditions})


def src(cid, passage, citation, locator, depth, note, quote=None):
    ev = {"citation_id": citation, "locator": locator, "depth": depth, "verified": False, "verification_note": note}
    if quote:
        assert len(quote.split()) <= 60, cid
        ev["quote"] = quote
    add(cid, "source", passage, evidence=ev)


def interp(cid, passage, rationale):
    add(cid, "interpretation", passage, rationale=rationale)


def defn(cid, passage, rationale):
    add(cid, "definition", passage, rationale=rationale)


def assume(cid, passage, rationale):
    add(cid, "assumption", passage, rationale=rationale)


# SPEC: filled in below once the manuscript is final.
exec((ROOT / "scripts" / "claims_spec.py").read_text(encoding="utf-8"))

ids = [c["id"] for c in claims]
assert len(ids) == len(set(ids)), "duplicate claim ids"
out = {"schema": 1, "coverage": "pending", "reviewed_manuscript_sha256": None, "claims": claims,
       "runs": [{"id": RUN, "required": True, "record": f"verification/{RUN}.json"}]}
(ROOT / "claims.yaml").write_text(yaml.safe_dump(out, sort_keys=False, allow_unicode=True, width=10000), encoding="utf-8")
print(len(claims), "claims;", sum(c["kind"] == "computation" for c in claims), "computation;",
      sum(c["kind"] == "source" for c in claims), "source")
