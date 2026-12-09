# Simulation and data checks

Everything reported as a number in the paper is computed by `run_all.py` and written to `output/results.json`; the figure is written to `../paper/figures/results.png`.

- `model.py`: exact accounting comparison of a turnover tax, a profit tax and an equity share in one firm; the identities are checked symbolically with sympy and the worked examples use exact rationals.
- `analysis.py`: check A (1848 codes against interwar democratic breakdown, exact Fisher tests over all 128 alternative codings) and check B (central tax share of GDP across both world wars, exact sign and permutation tests).
- `codes.py` and `protocol.md`: the coding rules and tables, fixed before the European rows of the data were inspected.
- `data/official_figures.json`: official fiscal figures for Singapore, Norway and China, transcribed with source, date and reference period.
- `fetch_data.py`: downloads the two external datasets and checks their SHA-256 hashes. The Boix-Miller-Rosato file (CC0 1.0) is committed; the Andersson-Brambor file states no licence and is kept in `data/raw/`, which is not committed.

Run:

```sh
uv sync
uv run python fetch_data.py      # once, needs network
uv run pytest -q
uv run python run_all.py
```

The recorded run used by the paper is made from the archive root with `./papers run unfinished-social-republic --id main --cwd simulation --artifact simulation/output/results.json --input simulation/data/bmr_democracy_v4.0.tab --input simulation/data/raw/SND1148-001-V1.0.csv --input simulation/data/official_figures.json -- uv run python run_all.py`.
