"""Tests for the exact tests and the accounting identities: uv run pytest -q"""
from fractions import Fraction as F

import analysis
import model


def test_fisher_tea_tasting():
    r = analysis.fisher_exact(3, 1, 1, 3)
    assert r["p_greater"] == F(17, 70)
    assert r["p_two_sided"] == F(34, 70)


def test_fisher_extreme():
    r = analysis.fisher_exact(4, 0, 0, 4)
    assert r["p_greater"] == F(1, 70)


def test_sign_test():
    assert analysis.sign_test(0, 4) == F(1, 8)
    assert analysis.sign_test(2, 4) == F(1)


def test_permutation_test():
    r = analysis.permutation_test([3.0, 4.0], [1.0, 2.0])
    assert r["splits"] == 6
    assert r["p_two_sided"] == F(2, 6)


def test_identities():
    assert all(model.symbolic_identities().values())


def test_worked_example():
    ex = model.worked_example()
    assert ex["turnover_tax"] == 25 and ex["profit"] == 20
    assert ex["profit_tax_plus_equity"] == 8.75
    assert ex["fair_price"]["net_gain_at_market_valuation"] == 0


def test_endowment():
    assert model.endowment_assets_needed(F(30, 100), F(3, 100)) == 10


def test_stratified_single_stratum_matches_fisher():
    # one stratum: the conditional test is Fisher's test
    f = analysis.fisher_exact(3, 2, 8, 10)
    s = analysis.stratified_exact([(23, 5, 11, 3)])
    assert s["p_greater"] == f["p_greater"] and s["p_less"] == f["p_less"]


def test_power_bounds():
    from fractions import Fraction as F
    assert analysis.fisher_power(5, 18, F(4, 9), F(4, 9)) <= F(5, 100)
    assert analysis.fisher_power(5, 18, F(1), F(4, 9)) > analysis.fisher_power(5, 18, F(4, 5), F(4, 9))
