"""Exact accounting comparison of a turnover tax, a profit tax and an equity stake in one firm.

All identities are checked symbolically with sympy; all worked examples use exact rationals.
"""
from fractions import Fraction as F

import sympy as sp

# Symbols: sales S, costs C, turnover-tax rate t, profit-tax rate tau, equity share a,
# cash-flow tax rate theta, investment I, market value V, price P, state valuation W.
S, C, t, tau, a, theta, I, R = sp.symbols("S C t tau a theta I R", real=True)
V0, V1, W1, P, Pi0, Pi1 = sp.symbols("V0 V1 W1 P Pi0 Pi1", real=True)


def symbolic_identities() -> dict:
    """Return each identity with a boolean that sympy confirms it."""
    profit = S - C
    out = {}

    # 1. A turnover tax exceeds pre-tax profit exactly when its rate exceeds the profit margin.
    #    t*S - (S - C) = S * (t - m), with m = (S - C)/S and S > 0.
    m = profit / S
    out["turnover_exceeds_profit_iff_rate_exceeds_margin"] = sp.simplify(t * S - profit - S * (t - m)) == 0

    # 2. Receipts of a profit tax plus an equity share with full payout: tau*pi + a*(1-tau)*pi.
    combined = tau * profit + a * (1 - tau) * profit
    out["combined_take_share"] = sp.simplify(combined / profit - (tau + a - a * tau)) == 0

    # 3. Brown (1948) equivalence: a cash-flow tax at rate theta with full loss offset yields the
    #    same public cash flow as an equity share theta that pays theta of the investment.
    #    Cash flow of the project: -I at the start, R later. Tax: -theta*I then theta*R.
    tax_flows = (-theta * I, theta * R)
    equity_flows = (-theta * I, theta * R)
    out["brown_cash_flow_tax_equals_equity_share"] = all(sp.simplify(x - y) == 0 for x, y in zip(tax_flows, equity_flows))

    # 4. Decomposition of the net fiscal gain of buying a share a at price P, possibly changing the
    #    firm's policy from 0 to 1 (control), with the state valuing its dividends at W1 and the
    #    market at V1 after the change (V0 before), plus the change in the profit-tax base:
    #    G = a*W1 - P + tau*(Pi1 - Pi0)
    #      = (a*V0 - P) + a*(V1 - V0) + a*(W1 - V1) + tau*(Pi1 - Pi0).
    G = a * W1 - P + tau * (Pi1 - Pi0)
    parts = (a * V0 - P) + a * (V1 - V0) + a * (W1 - V1) + tau * (Pi1 - Pi0)
    out["gain_decomposition"] = sp.simplify(G - parts) == 0

    # 5. At a fair price (P = a*V0), with no change of policy (V1 = V0, Pi1 = Pi0) and the state
    #    valuing risk as the market does (W1 = V1), the gain is zero.
    fair = G.subs({P: a * V0, V1: V0, W1: V0, Pi1: Pi0})
    out["fair_price_gain_is_zero"] = sp.simplify(fair) == 0
    return out


def endowment_assets_needed(spending_share: F, payout_rate: F) -> F:
    """Assets, as a multiple of GDP, whose payout at the given rate finances the spending share."""
    return spending_share / payout_rate


def worked_example() -> dict:
    """Firm with sales 100 and costs 80; all rates 25 percent; exact rationals."""
    sales, costs = F(100), F(80)
    profit = sales - costs
    rate = F(1, 4)
    turnover_tax = rate * sales
    profit_tax = rate * profit
    equity_no_tax = rate * profit
    equity_after_tax = rate * (profit - profit_tax)
    margin = profit / sales
    # Fair-price stake: expected after-tax dividends of 15 a year forever, market rate 6 percent,
    # state borrows at 3 percent. Market value 250; a 25 percent stake costs 62.5.
    div = profit - profit_tax
    r_market, r_state = F(6, 100), F(3, 100)
    v_market = div / r_market
    price = rate * v_market
    w_state_naive = rate * div / r_state
    return {
        "sales": float(sales),
        "costs": float(costs),
        "profit": float(profit),
        "margin": float(margin),
        "rate": float(rate),
        "turnover_tax": float(turnover_tax),
        "profit_tax": float(profit_tax),
        "equity_share_no_profit_tax": float(equity_no_tax),
        "equity_share_after_profit_tax": float(equity_after_tax),
        "profit_tax_plus_equity": float(profit_tax + equity_after_tax),
        "combined_take_share_of_profit": float((profit_tax + equity_after_tax) / profit),
        "turnover_tax_over_profit": float(turnover_tax / profit),
        "loss_after_turnover_tax": float(profit - turnover_tax),
        "fair_price": {
            "dividend_per_year": float(div),
            "market_rate": float(r_market),
            "state_borrowing_rate": float(r_state),
            "market_value": float(v_market),
            "price_of_stake": float(price),
            "net_gain_at_market_valuation": float(rate * v_market - price),
            "apparent_gain_at_borrowing_rate": float(w_state_naive - price),
            "annual_dividend_on_stake": float(rate * div),
            "annual_interest_on_purchase_debt": float(r_state * price),
        },
    }


def margin_curve(rate: F = F(1, 4), n: int = 41) -> list[dict]:
    """Receipts per 100 of sales as the profit margin varies from 0 to 40 percent."""
    rows = []
    for k in range(n):
        m = F(k, 100)
        profit = 100 * m
        pt = rate * profit
        rows.append({
            "margin": float(m),
            "turnover_tax": float(rate * 100),
            "profit_tax": float(pt),
            "equity_after_profit_tax": float(rate * (profit - pt)),
            "profit_tax_plus_equity": float(pt + rate * (profit - pt)),
            "profit": float(profit),
        })
    return rows
