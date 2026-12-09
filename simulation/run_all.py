"""Run every computation reported in the paper and write output/results.json and the figure.

uv run python run_all.py   (no network access; data are frozen under data/)
"""
import json
import platform
import sys
from fractions import Fraction as F
from pathlib import Path

import matplotlib
import sympy

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

import analysis  # noqa: E402
import model  # noqa: E402

HERE = Path(__file__).resolve().parent
OUT = HERE / "output"
FIG = HERE.parent / "paper" / "figures"


def jsonable(x):
    if isinstance(x, F):
        return {"exact": f"{x.numerator}/{x.denominator}", "value": float(x)}
    if isinstance(x, dict):
        return {str(k): jsonable(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [jsonable(v) for v in x]
    return x


def official() -> dict:
    """Ratios computed from official figures frozen in data/official_figures.json."""
    src = json.loads((HERE / "data" / "official_figures.json").read_text())
    sg = src["singapore"]["fy2026_estimates_sgd_billion"]
    no = src["norway"]
    cn = src["china"]
    pet = no["petroleum"]
    out = {
        "singapore": {
            "nirc_over_corporate_income_tax": sg["nirc"] / sg["corporate_income_tax"],
            "nirc_share_of_total_revenue": sg["nirc"] / sg["total_revenue"],
            "operating_share_of_total_revenue": sg["operating_revenue"] / sg["total_revenue"],
            "nirc_share_of_total_expenditure": sg["nirc"] / sg["total_expenditure"],
        },
        "norway": {
            "transfer_share_of_fund": no["structural_non_oil_deficit_nok_billion"] / no["fund_value_nok_billion"],
            "petroleum_taxes_share_of_cash_flow": pet["taxes"] / pet["net_government_cash_flow"],
            "sdfi_share_of_cash_flow": pet["sdfi_net_cash_flow"] / pet["net_government_cash_flow"],
            "equinor_share_of_cash_flow": pet["equinor_dividend"] / pet["net_government_cash_flow"],
        },
        "china": {
            "profit_over_revenue": cn["soe_total_profit_rmb_trillion"] / cn["soe_operating_revenue_rmb_trillion"],
            "taxes_payable_over_profit": cn["soe_taxes_payable_rmb_trillion"] / cn["soe_total_profit_rmb_trillion"],
            "state_capital_revenue_over_soe_profit": cn["state_capital_budget_revenue_rmb_billion"] / (1000 * cn["soe_total_profit_rmb_trillion"]),
            "transfer_over_soe_profit": cn["state_capital_transfer_to_general_budget_rmb_billion"] / (1000 * cn["soe_total_profit_rmb_trillion"]),
            "transfer_share_of_general_budget_revenue": cn["state_capital_transfer_to_general_budget_rmb_billion"] / (1000 * cn["general_public_budget_revenue_rmb_trillion"]),
            "taxes_payable_over_state_capital_revenue": (1000 * cn["soe_taxes_payable_rmb_trillion"]) / cn["state_capital_budget_revenue_rmb_billion"],
            # owner's share: profit remittances plus dividends; asset sales and other revenue excluded
            "owner_share_rmb_billion": cn["state_capital_revenue_components_rmb_billion"]["profit_income"] + cn["state_capital_revenue_components_rmb_billion"]["dividend_income"],
            "owner_share_over_soe_profit": (cn["state_capital_revenue_components_rmb_billion"]["profit_income"] + cn["state_capital_revenue_components_rmb_billion"]["dividend_income"]) / (1000 * cn["soe_total_profit_rmb_trillion"]),
            "taxes_payable_over_owner_share": (1000 * cn["soe_taxes_payable_rmb_trillion"]) / (cn["state_capital_revenue_components_rmb_billion"]["profit_income"] + cn["state_capital_revenue_components_rmb_billion"]["dividend_income"]),
            "asset_sales_share_of_state_capital_revenue": cn["state_capital_revenue_components_rmb_billion"]["property_rights_transfer"] / cn["state_capital_budget_revenue_rmb_billion"],
        },
    }
    out["endowment"] = {
        "assets_for_30pct_at_3pct": float(model.endowment_assets_needed(F(30, 100), F(3, 100))),
        "assets_for_3pct_at_3pct": float(model.endowment_assets_needed(F(3, 100), F(3, 100))),
    }
    return out


def figure(curve, a, b) -> None:
    plt.rcParams.update({"font.size": 17, "font.family": "DejaVu Sans"})
    fig, ax = plt.subplots(2, 2, figsize=(12, 10.5))

    p = ax[0, 0]
    m = [100 * r["margin"] for r in curve]
    p.plot(m, [r["turnover_tax"] for r in curve], label="25% turnover tax", lw=2.5, color="#1f4e79")
    p.plot(m, [r["profit"] for r in curve], label="pre-tax profit", lw=2, ls="--", color="#555555")
    p.plot(m, [r["profit_tax_plus_equity"] for r in curve], label="25% profit tax + 25% stake", lw=2.5, color="#c0504d")
    p.plot(m, [r["profit_tax"] for r in curve], label="25% profit tax", lw=2, color="#e3a31b")
    p.set_xlabel("profit margin (% of sales)")
    p.set_ylabel("per 100 of sales")
    p.set_title("(a) Claims on one firm")
    p.set_ylim(0, 60)  # headroom so the legend clears the dashed profit line
    p.legend(fontsize=15, frameon=False, loc="upper left")

    p = ax[0, 1]
    vals = sorted(float(v) for v in a["alternatives"]["p_greater_values"])
    p.hist(vals, bins=[i / 20 for i in range(21)], color="#1f4e79", edgecolor="white")  # a bin edge at 0.05
    p.axvline(0.05, color="#c0504d", ls="--", lw=2)
    p.set_xlabel("one-sided Fisher p\n(defeated 1848, breakdown)")
    p.set_ylabel("codings")
    p.set_title(f"(b) All {a['alternatives']['n_codings']} codings of 1848")

    for k, (war, title) in enumerate([("ww1", "(c) 1909-13 to 1920-24"), ("ww2", "(d) 1934-38 to 1947-51")]):
        p = ax[1, k]
        rows = [(c, r) for c, r in b[war]["countries"].items() if r["displacement"] is not None]
        for c, r in rows:
            col = "#c0504d" if r["group"] == "belligerent" else "#1f4e79"
            p.plot([0, 1], [r["pre_mean"], r["post_mean"]], color=col, lw=1.8, alpha=0.85)
        p.plot([], [], color="#c0504d", label="belligerent")
        p.plot([], [], color="#1f4e79", label="comparison")
        p.set_xticks([0, 1], ["pre-war mean", "post-war mean"])
        p.set_ylabel("central tax, % of GDP")
        p.set_title(title)
        p.legend(fontsize=15, frameon=False, loc="upper left")
    fig.tight_layout()
    FIG.mkdir(parents=True, exist_ok=True)
    fig.savefig(FIG / "results.png", dpi=200)
    OUT.mkdir(exist_ok=True)
    fig.savefig(OUT / "results.png", dpi=100)


def main() -> None:
    ident = model.symbolic_identities()
    ex = model.worked_example()
    curve = model.margin_curve()
    a = analysis.check_a()
    b = analysis.check_b()
    seed = analysis.seed_table_comparison()
    off = official()
    results = {
        "identities": ident,
        "identities_all_true": all(ident.values()),
        "worked_example": ex,
        "margin_curve": curve,
        "check_a": a,
        "check_b": b,
        "seed_table_vs_ab": seed,
        "official": off,
        "environment": {"python": sys.version.split()[0], "platform": platform.platform(),
                        "sympy": sympy.__version__, "matplotlib": matplotlib.__version__},
    }
    figure(curve, a, b)
    OUT.mkdir(exist_ok=True)
    (OUT / "results.json").write_text(json.dumps(jsonable(results), indent=2, ensure_ascii=False) + "\n")
    ok = results["identities_all_true"]
    print("identities all true:", ok)
    print("check A n_units", a["n_units"], "risk set", a["n_risk_set"], "uncoded", a["uncoded_units_excluded"])
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
