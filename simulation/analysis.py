"""Check A (1848 codes against interwar democratic breakdown) and check B (tax shares across the wars)."""
import csv
import itertools
from fractions import Fraction as F
from math import comb
from pathlib import Path

import codes

HERE = Path(__file__).resolve().parent
BMR = HERE / "data" / "bmr_democracy_v4.0.tab"
AB = HERE / "data" / "raw" / "SND1148-001-V1.0.csv"


# ---------------------------------------------------------------- exact tests
def fisher_exact(a: int, b: int, c: int, d: int) -> dict:
    """Exact Fisher test for [[a, b], [c, d]]; rows exposed/unexposed, columns event/no event.

    Returns the one-sided p-values for an excess (p_greater) and a deficit (p_less) of events in
    the exposed row and the two-sided
    p-value (sum of probabilities of tables no more probable than the observed one)."""
    n_exposed, n_total, k_events = a + b, a + b + c + d, a + c
    lo, hi = max(0, k_events - (c + d)), min(n_exposed, k_events)
    denom = comb(n_total, n_exposed)
    prob = {x: F(comb(k_events, x) * comb(n_total - k_events, n_exposed - x), denom) for x in range(lo, hi + 1)}
    p_obs = prob[a]
    greater = sum((p for x, p in prob.items() if x >= a), F(0))
    less = sum((p for x, p in prob.items() if x <= a), F(0))
    two = sum((p for p in prob.values() if p <= p_obs), F(0))
    odds = None if b * c == 0 else F(a * d, b * c)
    return {"table": [[a, b], [c, d]], "p_greater": greater, "p_less": less, "p_two_sided": two, "odds_ratio": odds}


def sign_test(k: int, n: int) -> F:
    """Exact two-sided binomial test of k successes in n trials at probability one half."""
    probs = [F(comb(n, j), 2 ** n) for j in range(n + 1)]
    return sum((p for p in probs if p <= probs[k]), F(0))


def permutation_test(x: list[float], y: list[float]) -> dict:
    """Exact two-sided permutation test of the difference in means, enumerating all splits."""
    pooled = x + y
    n, k = len(pooled), len(x)
    total = sum(pooled)
    obs = sum(x) / k - sum(y) / (n - k)
    count = 0
    splits = 0
    eps = 1e-9
    for idx in itertools.combinations(range(n), k):
        sx = sum(pooled[i] for i in idx)
        diff = sx / k - (total - sx) / (n - k)
        if abs(diff) >= abs(obs) - eps:
            count += 1
        splits += 1
    return {"difference": obs, "p_two_sided": F(count, splits), "splits": splits}


# ---------------------------------------------------------------- check A
def load_bmr() -> dict:
    """Map each European unit (table name) to {year: (democracy, democracy_trans)} for 1919-1938."""
    units: dict = {}
    names_seen = set()
    with BMR.open(newline="") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            cc, yr = int(row["ccode"]), int(row["year"])
            if not (200 <= cc < 400 and 1919 <= yr <= 1938):
                continue
            name = row["country"].strip('"')
            names_seen.add(name)
            if name in codes.MICROSTATES:
                continue
            key = codes.NAME_MAP.get(name, name)
            if row["democracy"].strip() == "":
                continue
            # democracy_trans is blank in a unit's first year in the data: no recorded change.
            tr = int(row["democracy_trans"]) if row["democracy_trans"].strip() != "" else 0
            units.setdefault(key, {})[yr] = (int(row["democracy"]), tr)
    return {"units": units, "names_seen": sorted(names_seen)}


def check_a() -> dict:
    data = load_bmr()
    units = data["units"]
    uncoded = sorted(u for u in units if u not in codes.CODES_1848)
    rows = []
    for u in sorted(units):
        if u in uncoded:
            continue
        years = units[u]
        ever_dem = any(d == 1 for d, _ in years.values())
        breakdown = any(tr == -1 for _, tr in years.values())
        breakdown_years = sorted(y for y, (_, tr) in years.items() if tr == -1)
        dem_1938 = years.get(1938, (None, None))[0]
        rows.append({"unit": u, "code": codes.CODES_1848[u], "ever_democratic_1919_1938": ever_dem,
                     "breakdown_1919_1938": breakdown, "breakdown_years": breakdown_years,
                     "democracy_1938": dem_1938})

    def tables(code_of: dict, target: str) -> dict:
        risk = [r for r in rows if r["ever_democratic_1919_1938"]]
        a = sum(1 for r in risk if code_of[r["unit"]] == target and r["breakdown_1919_1938"])
        b = sum(1 for r in risk if code_of[r["unit"]] == target and not r["breakdown_1919_1938"])
        c = sum(1 for r in risk if code_of[r["unit"]] != target and r["breakdown_1919_1938"])
        d = sum(1 for r in risk if code_of[r["unit"]] != target and not r["breakdown_1919_1938"])
        allu = [r for r in rows if r["democracy_1938"] is not None]
        a2 = sum(1 for r in allu if code_of[r["unit"]] == target and r["democracy_1938"] == 0)
        b2 = sum(1 for r in allu if code_of[r["unit"]] == target and r["democracy_1938"] == 1)
        c2 = sum(1 for r in allu if code_of[r["unit"]] != target and r["democracy_1938"] == 0)
        d2 = sum(1 for r in allu if code_of[r["unit"]] != target and r["democracy_1938"] == 1)
        return {"breakdown": fisher_exact(a, b, c, d), "autocracy_1938": fisher_exact(a2, b2, c2, d2)}

    primary = {u: r["code"] for u, r in ((r["unit"], r) for r in rows)}
    res = {"n_units": len(rows), "n_risk_set": sum(r["ever_democratic_1919_1938"] for r in rows),
           "uncoded_units_excluded": uncoded, "bmr_names_seen": data["names_seen"], "rows": rows,
           "primary": {"R_vs_rest": tables(primary, "R"), "S_vs_rest": tables(primary, "S")}}

    # breakdown rates by primary code within the risk set
    rates = {}
    for code in "RSN":
        risk = [r for r in rows if r["ever_democratic_1919_1938"] and r["code"] == code]
        rates[code] = {"n": len(risk), "breakdowns": sum(r["breakdown_1919_1938"] for r in risk),
                       "units": [r["unit"] for r in risk],
                       "breakdown_units": [r["unit"] for r in risk if r["breakdown_1919_1938"]]}
    res["by_code"] = rates
    res["autocracy_1938_by_code"] = {
        code: {"n": sum(1 for r in rows if r["code"] == code and r["democracy_1938"] is not None),
               "autocracies": sum(1 for r in rows if r["code"] == code and r["democracy_1938"] == 0)}
        for code in "RSN"}

    # all 2^7 alternative codings
    alts = sorted(codes.ALTERNATIVES)
    pg, pt, pl_s, pt_s, codings = [], [], [], [], []
    for mask in itertools.product([0, 1], repeat=len(alts)):
        code_of = dict(primary)
        for flag, u in zip(mask, alts):
            if flag and u in code_of:
                code_of[u] = codes.ALTERNATIVES[u]
        t = tables(code_of, "R")["breakdown"]
        pg.append(t["p_greater"])
        codings.append({u: code_of[u] for u in alts})
        pt.append(t["p_two_sided"])
        ts = tables(code_of, "S")["breakdown"]
        pl_s.append(ts["p_less"])
        pt_s.append(ts["p_two_sided"])
    res["alternatives"] = {
        "n_codings": len(pg),
        "R_breakdown_p_greater_min": min(pg), "R_breakdown_p_greater_max": max(pg),
        "R_breakdown_p_two_sided_min": min(pt), "R_breakdown_p_two_sided_max": max(pt),
        "R_breakdown_codings_p_greater_below_005": sum(1 for p in pg if p < F(5, 100)),
        "p_greater_values": pg,
        "R_breakdown_p_greater_argmin_coding": codings[pg.index(min(pg))],
        "R_breakdown_p_greater_argmin_table": tables({**primary, **codings[pg.index(min(pg))]}, "R")["breakdown"]["table"],
        "S_breakdown_p_less_min": min(pl_s), "S_breakdown_p_less_max": max(pl_s),
        "S_breakdown_p_two_sided_min": min(pt_s), "S_breakdown_p_two_sided_max": max(pt_s),
        "S_breakdown_codings_p_two_sided_below_005": sum(1 for p in pt_s if p < F(5, 100)),
    }
    return res


# ---------------------------------------------------------------- check B
def load_ab() -> dict:
    out: dict = {}
    with AB.open(newline="", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            v = row["centaxgdp"].strip()
            if v == "" or v.startswith("."):  # blank or Stata extended missing code (.a, .b, ...)
                continue
            out.setdefault(row["cname"], {})[int(row["year"])] = float(v)
    return out


def window_mean(series: dict, lo: int, hi: int):
    vals = [series[y] for y in range(lo, hi + 1) if y in series]
    return sum(vals) / len(vals) if len(vals) >= codes.MIN_YEARS_IN_WINDOW else None


def check_b() -> dict:
    data = load_ab()
    scale = 100.0 if max(max(s.values()) for s in data.values()) <= 1.5 else 1.0
    res = {"countries_in_data": sorted(data), "share_scale_to_percent": scale}
    for war, w in codes.WINDOWS.items():
        bell = codes.BELLIGERENT_WW1 if war == "ww1" else codes.BELLIGERENT_WW2
        excl = set() if war == "ww1" else codes.EXCLUDED_WW2
        y0, y1 = w["in_war"]
        per = {}
        for c, s in sorted(data.items()):
            if c in excl:
                continue
            row = {"group": "belligerent" if c in bell else "comparison"}
            row["in_war_start"] = s[y0] * scale if y0 in s else None
            row["in_war_end"] = s[y1] * scale if y1 in s else None
            row["in_war_change"] = (row["in_war_end"] - row["in_war_start"]) if None not in (row["in_war_start"], row["in_war_end"]) else None
            pre, post = window_mean(s, *w["pre"]), window_mean(s, *w["post"])
            row["pre_mean"] = pre * scale if pre is not None else None
            row["post_mean"] = post * scale if post is not None else None
            row["displacement"] = (row["post_mean"] - row["pre_mean"]) if None not in (row["pre_mean"], row["post_mean"]) else None
            per[c] = row
        summary = {}
        for measure in ("in_war_change", "displacement"):
            b = [r[measure] for r in per.values() if r["group"] == "belligerent" and r[measure] is not None]
            n = [r[measure] for r in per.values() if r["group"] == "comparison" and r[measure] is not None]
            rb = sum(1 for v in b if v > 0)
            rn = sum(1 for v in n if v > 0)
            summary[measure] = {
                "belligerent_n": len(b), "belligerent_rises": rb, "belligerent_sign_p": sign_test(rb, len(b)) if b else None,
                "belligerent_mean_change": sum(b) / len(b) if b else None,
                "comparison_n": len(n), "comparison_rises": rn,
                "comparison_mean_change": sum(n) / len(n) if n else None,
                "belligerent_countries": sorted(c for c, r in per.items() if r["group"] == "belligerent" and r[measure] is not None),
                "comparison_countries": sorted(c for c, r in per.items() if r["group"] == "comparison" and r[measure] is not None),
                "permutation": permutation_test(b, n) if b and n else None,
            }
        res[war] = {"windows": w, "countries": per, "summary": summary}
    return res


def seed_table_comparison() -> dict:
    """Decade means of centaxgdp for the three countries in the seed table, 1870s to 1930s."""
    data = load_ab()
    scale = 100.0 if max(max(s.values()) for s in data.values()) <= 1.5 else 1.0
    seed = {  # seed table: tax revenue as % of national income, attributed to the ERoEH, unverified
        "United Kingdom": [7.5, 8.9, 8.4, 9.7, 10.8, 21.4, 20.6],
        "France": [8.0, 8.0, 8.8, 8.8, 7.6, 13.9, 18.7],
        "United States": [6.6, 6.1, 6.6, 6.1, 7.2, 11.2, 16.6],
    }
    decades = [1870, 1880, 1890, 1900, 1910, 1920, 1930]
    out = {}
    for c, sv in seed.items():
        s = data.get(c, {})
        rows = []
        for dec, v in zip(decades, sv):
            vals = [s[y] * scale for y in range(dec, dec + 10) if y in s]
            rows.append({"decade": dec, "seed": v, "ab_mean": (sum(vals) / len(vals)) if vals else None, "ab_years": len(vals)})
        out[c] = rows
    return out
